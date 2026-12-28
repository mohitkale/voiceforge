import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock

import numpy as np
import pytest
import soundfile as sf

from app.engines import f5_tts


@pytest.mark.parametrize("seconds", [7, 12, 15])
async def test_transcribe_only_retained_speech(seconds, tmp_path, monkeypatch, settings):
    source = tmp_path / "reference.wav"
    clipped = tmp_path / "processed.wav"
    sf.write(source, np.zeros(16000 * seconds), 16000)
    sf.write(clipped, np.zeros(16000 * 11), 16000)
    inputs = []

    def preprocess(path, ref_text, show_info):
        assert Path(path).name == "f5_ref.wav"
        assert ref_text.strip()  # Never invoke F5's internal ASR.
        return str(clipped), ref_text

    def transcribe(path, *, language, device):
        inputs.append(Path(path))
        assert device == "cpu"
        return "Transcript."

    monkeypatch.setitem(
        sys.modules,
        "f5_tts.infer.utils_infer",
        SimpleNamespace(preprocess_ref_audio_text=preprocess),
    )
    monkeypatch.setattr(f5_tts, "transcribe_reference_audio", transcribe)
    engine = f5_tts.F5TtsEngine()
    monkeypatch.setattr(engine, "_ensure_loaded", AsyncMock())
    artifact = await engine.create_voice(f"f5-{seconds}", [source], "instant", "en")
    persisted = settings.data_dir / artifact.data["ref_audio_path"]
    assert persisted.read_bytes() == source.read_bytes()
    assert inputs == [clipped if seconds > 12 else persisted]
    assert artifact.data["ref_text"] == "Transcript."
