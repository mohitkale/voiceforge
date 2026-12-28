"""Contract tests for hosted worker SDKs, without importing model weights."""

import argparse
import sys
from types import SimpleNamespace

import numpy as np
import soundfile as sf

from scripts import chatterbox_worker, voxcpm2_worker


def test_voxcpm_seeds_the_worker_before_generation(monkeypatch, tmp_path):
    calls = []

    def generate(*, text, reference_wav_path, cfg_value, inference_timesteps):
        # The published 2.0.3 generator rejects a seed keyword.
        assert text == "(happy)We won."
        assert reference_wav_path == str(ref)
        assert (cfg_value, inference_timesteps) == (2.0, 10)
        calls.append("generate")
        return np.zeros(4800, dtype=np.float32)

    def load(path, *, load_denoiser, local_files_only, device, optimize):
        assert path == str(tmp_path)
        assert local_files_only and not load_denoiser and not optimize
        assert device == "cuda"
        return SimpleNamespace(generate=generate, tts_model=SimpleNamespace(sample_rate=48000))

    monkeypatch.setitem(sys.modules, "torch", SimpleNamespace(manual_seed=calls.append))
    monkeypatch.setitem(
        sys.modules, "voxcpm", SimpleNamespace(VoxCPM=SimpleNamespace(from_pretrained=load))
    )
    monkeypatch.setattr("random.seed", lambda seed: calls.append(("python", seed)))
    monkeypatch.setattr(np.random, "seed", lambda seed: calls.append(("numpy", seed)))
    ref = tmp_path / "reference.wav"
    ref.touch()
    output = tmp_path / "output.wav"
    args = argparse.Namespace(
        model_dir=str(tmp_path), ref_audio=str(ref), output=str(output), text="We won.",
        style="happy", device="cuda", ref_text=None, seed=17,
    )
    assert voxcpm2_worker.cmd_synthesize(args) == 0
    assert calls == [("python", 17), ("numpy", 17), 17, "generate"]
    assert sf.info(output).samplerate == 48000


def test_chatterbox_setup_selects_multilingual_v3(monkeypatch, tmp_path):
    downloaded = {}

    def snapshot(**kwargs):
        downloaded.update(kwargs)

    monkeypatch.setitem(sys.modules, "huggingface_hub", SimpleNamespace(snapshot_download=snapshot))
    args = argparse.Namespace(model_dir=str(tmp_path), revision="5bb1f6e")
    assert chatterbox_worker.cmd_setup(args) == 0
    assert downloaded["revision"] == args.revision
    assert {"t3_mtl23ls_v3.safetensors", "ve.pt", "s3gen.pt"} <= set(downloaded["allow_patterns"])
