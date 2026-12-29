"""Verify the exact Colab edit and the API path without loading a model."""

import hashlib
import io
import json
from pathlib import Path

import numpy as np
import pytest
import soundfile as sf

from app.engines import voxcpm2
from app.engines.base import SynthesizeOptions, VoiceArtifact
from app.engines.pauses import quiet_gaps, shorten_pauses
from app.engines.registry import get_engine
from app.engines.wav_output import to_wav_bytes
from tests.test_synth_api import _create_ready_voice

ROOT = Path(__file__).resolve().parents[1]


def test_trim_only_internal_gaps_and_preserve_edges():
    speech = np.full(100, 0.2, dtype=np.float32)
    pad = np.zeros(900, np.float32)
    short = np.zeros(400, np.float32)
    audio = np.concatenate([pad, speech, pad, speech, short, speech, pad, speech, pad])
    expected = np.concatenate(
        [pad, speech, pad[:320], speech, short, speech, pad[:320], speech, pad]
    )
    np.testing.assert_array_equal(shorten_pauses(audio, 1000, 320), expected)
    assert shorten_pauses(audio, 1000, None) is audio
    assert shorten_pauses(expected, 1000, 320) is expected
    assert len(shorten_pauses(audio, 1000, 500)) == len(audio) - 800


def test_low_energy_speech_silence_and_short_input():
    for audio in (np.zeros(6000), np.ones(8), np.empty(0)):
        assert quiet_gaps(audio, 48000) == []
        assert shorten_pauses(audio, 48000, 320) is audio
    audio = np.full(12000, 0.0001)
    audio[:1000] = 0.001
    audio[-1000:] = 0.001
    assert shorten_pauses(audio, 16000, 320) is audio


def test_colab_edits_reproduce_exactly():
    data = json.loads((ROOT / "docs/benchmarks/voxcpm2-revisions.json").read_text())
    count = 0
    for row in data["rows"] + data["followup"]:
        path = ROOT / "docs/listen/audio" / row["file"]
        audio, rate = sf.read(path, dtype="float32")
        paced = shorten_pauses(audio, rate, 320)
        if "paced" not in row:
            assert paced is audio
            continue
        wav = to_wav_bytes(paced, rate, rate)
        assert hashlib.sha256(wav).hexdigest() == row["paced"]["sha256"]
        count += 1
    assert count > 0


@pytest.mark.parametrize("target", [199, 1501, 320.5, True])
def test_invalid_limits(client, target):
    body = {"voiceId": "unused", "text": "Hi", "pauseLimitMs": target}
    assert client.post("/v1/synthesize", json=body).status_code == 422


def test_api_forwards_timing_and_style(client, monkeypatch):
    voice = _create_ready_voice(client)
    engine = get_engine(voice["engineId"])
    original = engine.synthesize
    received = []

    async def record(voice_id, artifact, text, opts):
        received.append((opts.pause_limit_ms, opts.style, opts.seed))
        return await original(voice_id, artifact, text, opts)

    monkeypatch.setattr(engine, "synthesize", record)
    body = {"voiceId": voice["id"], "text": "We won!", "style": "cheerful"}
    for options in ({}, {"pauseLimitMs": 500, "seed": 43}, {"pauseLimitMs": None, "seed": 0}):
        assert client.post("/v1/synthesize", json={**body, **options}).status_code == 200
    assert received == [(320, "cheerful", 42), (500, "cheerful", 43), (None, "cheerful", 0)]
    for invalid in (-1, 2**32, 1.5, True, None, "43"):
        assert client.post("/v1/synthesize", json={**body, "seed": invalid}).status_code == 422
    assert len(received) == 3


@pytest.mark.parametrize(("target", "frames"), [(None, 48000), (320, 24960)])
async def test_engine_applies_pacing_before_export(target, frames, settings, monkeypatch, tmp_path):
    async def worker(*, args, **kwargs):
        assert args[args.index("--style") + 1] == "warm"
        assert args[args.index("--seed") + 1] == ("42" if target is None else "43")
        signal = np.ones(48000, dtype=np.float32) * 0.1
        signal[4800:-4800] = 0.0
        sf.write(args[args.index("--output") + 1], signal, 48000)

    monkeypatch.setattr(voxcpm2, "resolve_voxcpm2_python", lambda: tmp_path / "python")
    monkeypatch.setattr(voxcpm2, "resolve_voxcpm2_model_dir", lambda: tmp_path)
    monkeypatch.setattr(voxcpm2, "run_worker", worker)
    monkeypatch.setattr(voxcpm2, "resolve_torch_device", lambda _: "cpu")
    monkeypatch.setattr(voxcpm2, "artifacts_dir", lambda _: tmp_path)
    ref = tmp_path / "test.wav"
    ref.touch()
    artifact = VoiceArtifact(
        engine_id="voxcpm2", tier="instant", data={"ref_audio_path": str(ref)}
    )
    seed_opts = {} if target is None else {"seed": 43}
    opts = SynthesizeOptions(sample_rate=48000, style="warm", pause_limit_ms=target, **seed_opts)
    result = await voxcpm2.VoxCpm2Engine().synthesize("test", artifact, "Hello.", opts)
    assert sf.info(io.BytesIO(result)).frames == frames
