"""Verify the two environments used the same public inputs and the shipped clips match."""

import hashlib
import json
import wave
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
ROOM = ROOT / "docs/listen"
GPU = ROOM / "gpu"


def test_gpu_public_pairs():
    prior = json.loads((ROOT / "docs/benchmarks/voxcpm2-revisions.json").read_text("utf-8"))
    run = json.loads((GPU / "results.json").read_text("utf-8"))
    baseline = {(r["model"], r["id"]): r for r in prior["rows"]}
    assert len(run["rows"]) == len(baseline) == 40
    for key in ("revisions", "weights_sha256", "reference_sha256", "seed"):
        assert run[key] == prior[key]
    assert "RTX 5090" in run["hardware"]
    assert run["packages"] == json.loads(
        json.dumps(prior["packages"]).replace("+cu126", "+cu128")
    )
    files = set()
    for row in run["rows"]:
        reference = baseline.pop((row["model"], row["id"]))
        for key in ("input", "text", "rate", "language", "style", "seed"):
            assert row[key] == reference[key]
        for key, value in row["t4"].items():
            assert reference[key] == value
        assert row["file"] == f"{row['model']}-{row['id']}.wav"
        files.add(row["file"])
        for take, folder in [(row, GPU), (reference, ROOM / "audio")]:
            path = folder / take["file"]
            assert hashlib.sha256(path.read_bytes()).hexdigest() == take["sha256"]
            assert take["runtime"] > 0 and take["clipped"] == 0
            with wave.open(str(path)) as wav:
                assert (wav.getframerate(), wav.getnchannels(), wav.getsampwidth()) == (48000, 1, 2)
                assert abs(wav.getnframes() / 48000 - take["seconds"]) < 0.0001
    assert not baseline
    assert {p.name for p in GPU.glob("*.wav")} == files


def test_gpu_headline_matches_neutral_subset():
    run = json.loads((GPU / "results.json").read_text("utf-8"))
    neutral = [
        r for r in run["rows"]
        if r["model"] == "original" and not r["style"] and r["id"] != "past-hint"
    ]
    assert len(neutral) == 13 and sum(r["language"] == "en" for r in neutral) == 7
    t4 = median(r["t4"]["runtime"] / r["t4"]["seconds"] for r in neutral)
    rtx = median(r["runtime"] / r["seconds"] for r in neutral)
    assert f"{t4 / rtx:.2f}× faster" in (ROOT / "README.md").read_text("utf-8")
    assert 'href="gpu/"' in (ROOM / "index.html").read_text("utf-8")
