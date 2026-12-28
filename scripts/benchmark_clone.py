"""Time one synthetic clone, the first synthesis and five repeat requests.

Run against a private, newly started VoiceForge instance on loopback.
The fixed fixture is synthetic. No user-supplied recordings are accepted.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import statistics
import sys
import time
from pathlib import Path

import httpx
import soundfile as sf

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.benchmarking import BenchmarkCase, BenchmarkObservation, score_observation  # noqa: E402

REFERENCE = ROOT / "scripts/fixtures/f5_reference_en.wav"
TEXT = "The birch canoe slid on the smooth planks."


def wait_ready(client, voice_id, timeout):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        voice = client.get(f"/v1/voices/{voice_id}").raise_for_status().json()
        if voice["status"] == "ready":
            return
        if voice["status"] == "failed":
            raise RuntimeError(voice.get("errorMessage") or "Voice creation failed")
        time.sleep(0.25)
    raise TimeoutError("Voice creation timed out")


def measure(path: Path, latency: float) -> dict:
    case = BenchmarkCase(id="birch-en", language_group="english", language="en", text=TEXT)
    score = score_observation(
        case,
        BenchmarkObservation(case_id=case.id, generated_audio=path, latency_seconds=latency),
    )
    info = sf.info(path)
    if info.format != "WAV" or info.channels != 1 or info.frames == 0 or score.peak_dbfs is None:
        raise ValueError(f"Expected non-silent mono WAV at {path}")
    return {
        **score.model_dump(exclude_none=True),
        "file": path.name,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "sample_rate": info.samplerate,
    }


def benchmark(client, engine: str, output: Path, hardware: str, timeout: float) -> dict:
    health = client.get("/healthz").raise_for_status().json()
    if health.get("service") != "voiceforge":
        raise ValueError("Expected a VoiceForge server")
    reference = REFERENCE.read_bytes()
    output.mkdir(parents=True, exist_ok=False)
    start = time.perf_counter()
    created = client.post(
        "/v1/voices",
        data={
            "name": "Synthetic English demo",
            "engine_id": engine,
            "tier": "instant",
            "consent": "true",
            "language": "en",
        },
        files={"files": (REFERENCE.name, reference, "audio/wav")},
    ).raise_for_status()
    voice_id = created.json()["id"]
    takes = []
    try:
        wait_ready(client, voice_id, timeout)
        elapsed = round(time.perf_counter() - start, 4)
        print(f"Clone ready in {elapsed:.3f} s", flush=True)
        for number in range(6):
            payload = {"voiceId": voice_id, "language": "en", "text": TEXT}
            start = time.perf_counter()
            response = client.post("/v1/synthesize", json=payload)
            latency = time.perf_counter() - start
            if response.is_error:
                raise RuntimeError(f"Synthesis {response.status_code}: {response.text[:400]}")
            path = output / f"take-{number}.wav"
            path.write_bytes(response.content)
            take = measure(path, round(latency, 4))
            takes.append(take)
            print(f"{path.name}  {latency:.3f} s  RTF {take['real_time_factor']:.3f}", flush=True)
    finally:
        client.delete(f"/v1/voices/{voice_id}").raise_for_status()

    return {
        "service_version": health["version"],
        "engine": engine,
        "hardware": hardware,
        "reference": REFERENCE.name,
        "reference_sha256": hashlib.sha256(reference).hexdigest(),
        "reference_seconds": round(sf.info(REFERENCE).duration, 4),
        "text": TEXT,
        "clone_seconds": elapsed,
        "first": takes[0],
        "repeats": takes[1:],
        "median_repeat_seconds": statistics.median(t["latency_seconds"] for t in takes[1:]),
        "median_repeat_rtf": statistics.median(t["real_time_factor"] for t in takes[1:]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", default="openvoice-v2")
    parser.add_argument("--port", type=int, default=8089)
    parser.add_argument("--hardware", required=True)
    parser.add_argument("--output", type=Path, required=True, help="New folder for JSON and WAVs")
    parser.add_argument("--timeout", type=float, default=600, help="Seconds per operation")
    args = parser.parse_args()
    token = os.getenv("VOICEFORGE_API_TOKEN")
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    with httpx.Client(
        base_url=f"http://127.0.0.1:{args.port}",
        headers=headers,
        timeout=args.timeout,
        trust_env=False,
    ) as client:
        report = benchmark(client, args.engine, args.output, args.hardware, args.timeout)
    target = args.output / "report.json"
    target.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print(f"Report: {target}")


if __name__ == "__main__":
    main()
