"""Score all six files from benchmark_clone.py against the synthetic fixture.

Run inside the benchmark environment after collecting latency measurements.
The JSON includes ASR hypotheses. Never use the target text as an ASR prompt.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import statistics
import sys
from importlib.metadata import version
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.benchmarking import word_error_rate  # noqa: E402

REFERENCE = ROOT / "scripts/fixtures/f5_reference_en.wav"


def score(folder: Path) -> dict:
    report = json.loads((folder / "report.json").read_text())
    if hashlib.sha256(REFERENCE.read_bytes()).hexdigest() != report["reference_sha256"]:
        raise ValueError("The reference differs from the measured run")
    takes = [report["first"], *report["repeats"]]
    if len(takes) != 6:
        raise ValueError("Expected six takes")
    for i, take in enumerate(takes):
        path = folder / f"take-{i}.wav"
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if path.name != take["file"] or digest != take["sha256"]:
            raise ValueError(f"Unexpected or changed take {i}")

    import whisper
    from resemblyzer import VoiceEncoder, preprocess_wav

    encoder = VoiceEncoder(device="cpu")
    ref = encoder.embed_utterance(preprocess_wav(REFERENCE))
    model = whisper.load_model("base.en", device="cpu")
    report["asr"] = "Whisper base.en · openai-whisper " + version("openai-whisper")
    report["speaker_encoder"] = "Resemblyzer " + version("resemblyzer")
    for take in takes:
        wav = folder / take["file"]
        decoded = model.transcribe(str(wav), fp16=False, language="en", temperature=0.0)
        hyp = decoded["text"].strip()
        gen = encoder.embed_utterance(preprocess_wav(wav))
        similarity = float((ref @ gen) / (np.linalg.norm(ref) * np.linalg.norm(gen)))
        take.update(
            hypothesis=hyp,
            wer=word_error_rate(report["text"], hyp),
            speaker_similarity=round(similarity, 5),
        )
    report["mean_wer"] = statistics.mean(t["wer"] for t in takes)
    report["median_speaker_similarity"] = round(
        statistics.median(t["speaker_similarity"] for t in takes), 6
    )
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    target = args.folder / "scored.json"
    target.write_text(json.dumps(score(args.folder), indent=2, allow_nan=False) + "\n")
    print(f"Scores: {target}")
