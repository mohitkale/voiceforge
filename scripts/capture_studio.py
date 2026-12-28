"""Capture the real Studio on an isolated, empty loopback deployment."""

from __future__ import annotations

import argparse
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

REFERENCE = Path(__file__).resolve().parents[1] / "scripts/fixtures/f5_reference_en.wav"
TEXT = "The birch canoe slid on the smooth planks."


def capture(port: int, output: Path):
    base = f"http://127.0.0.1:{port}"
    token = os.getenv("VOICEFORGE_API_TOKEN")
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1180, "height": 1500}, device_scale_factor=1)
        check = page.request.get(base + "/v1/voices", headers=headers, max_redirects=0)
        if not check.ok or check.json() != []:
            raise RuntimeError("Use an empty, isolated VoiceForge instance for public captures")
        output.mkdir(parents=True, exist_ok=True)
        page.route(base + "/v1/**", lambda r: r.continue_(headers={**r.request.headers, **headers}))
        page.goto(base + "/", wait_until="domcontentloaded")
        engine = page.locator("#engines .engine", has_text="openvoice-v2")
        engine.locator(".pill.ready").wait_for()
        engine.click()
        page.locator("#sample").set_input_files(REFERENCE)
        page.locator("#voiceName").fill("Synthetic English demo")
        page.locator("#synthText").fill(TEXT)
        page.locator("#consent").check()
        page.evaluate("document.fonts.ready")
        page.locator("header").click()
        panel = page.locator("section.panel").first
        rect = panel.bounding_box()
        edge = page.locator("#consent").bounding_box()["y"] + 85
        page.screenshot(path=output / "reference.png", clip={**rect, "height": edge - rect["y"]})
        with page.expect_response(
            lambda r: r.url.endswith("/v1/voices") and r.request.method == "POST", timeout=120000
        ) as created:
            page.locator("#cloneBtn").click()
        if not created.value.ok:
            raise RuntimeError(f"Upload failed: {created.value.status}")
        voice = created.value.json()["id"]
        try:
            page.locator("#voiceSelect option", has_text="Synthetic English demo").wait_for(
                state="attached", timeout=180000
            )
            with page.expect_response("**/v1/synthesize", timeout=180000) as result:
                page.locator("#synthBtn").click()
            if not result.value.ok or not result.value.body().startswith(b"RIFF"):
                raise RuntimeError("Studio did not generate a WAV")
            page.wait_for_function("document.querySelector('#player').ended", timeout=45000)
            page.locator("header").click()
            page.set_viewport_size({"width": 1180, "height": 930})
            page.screenshot(path=output / "voiceforge-studio.png", full_page=True)
            page.set_viewport_size({"width": 1180, "height": 1500})
            box = page.locator("#engines").bounding_box()
            bottom = page.locator("#log").bounding_box()
            page.screenshot(
                path=output / "clone.png",
                clip={
                    "x": rect["x"],
                    "y": box["y"] - 10,
                    "width": rect["width"],
                    "height": bottom["y"] + bottom["height"] - box["y"] + 20,
                },
            )
            side = page.locator("section.panel").last.bounding_box()
            row = page.locator("#voices .voice").bounding_box()
            page.screenshot(
                path=output / "synthesis.png",
                clip={
                    **side,
                    "height": row["y"] + row["height"] - side["y"] + 20,
                },
            )
            print("Studio upload, clone, synthesis and playback passed")
        finally:
            removed = page.request.delete(base + "/v1/voices/" + voice, headers=headers)
            if not removed.ok:
                raise RuntimeError("Failed to remove demo voice")
            browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8089)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    capture(args.port, args.output)
