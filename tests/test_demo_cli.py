import sys
from types import ModuleType

import pytest

from app.engines.openvoice_v2 import OpenVoiceV2Engine
from app.engines.xtts_v2 import XttsV2Engine
from scripts import e2e_smoke_test


@pytest.mark.parametrize("flag", ["--out", "--output-wav"])
def test_documented_demo_arguments(monkeypatch, tmp_path, flag):
    options = {}
    target = tmp_path / "demo.wav"
    monkeypatch.setattr(sys, "argv", ["smoke", "--text", "A test.", flag, str(target)])
    monkeypatch.setattr(e2e_smoke_test, "run_smoke", lambda **kw: options.update(kw))
    e2e_smoke_test.main()
    assert options["out_path"] == target
    assert options["text"] == "A test."


@pytest.mark.parametrize("engine", [OpenVoiceV2Engine, XttsV2Engine])
def test_coqui_needs_importable_api(monkeypatch, engine):
    # A plain import of the package can succeed when an API dependency is missing.
    monkeypatch.setitem(sys.modules, "TTS", ModuleType("TTS"))
    api = ModuleType("TTS.api")
    monkeypatch.setitem(sys.modules, "TTS.api", api)
    assert not engine().is_ready()
    monkeypatch.setattr(api, "TTS", object, raising=False)
    assert engine().is_ready()


def test_clone_benchmark_measures_all_takes_and_cleans_up(tmp_path):
    import httpx

    from scripts.benchmark_clone import REFERENCE, benchmark

    sample = REFERENCE.read_bytes()
    calls = []

    def handle(request):
        path = request.url.path
        calls.append((request.method, path))
        if path == "/healthz":
            return httpx.Response(200, json={"service": "voiceforge", "version": "test"})
        if path == "/v1/voices":
            assert sample in request.content
            return httpx.Response(201, json={"id": "demo"})
        if path == "/v1/voices/demo":
            return httpx.Response(200, json={"status": "ready"})
        assert path == "/v1/synthesize"
        return httpx.Response(200, content=sample)

    with httpx.Client(transport=httpx.MockTransport(handle), base_url="http://test") as client:
        result = benchmark(client, "openvoice-v2", tmp_path / "run", "unit test", 2)
    assert calls[-1] == ("DELETE", "/v1/voices/demo")
    assert result["first"]["file"] == "take-0.wav"
    assert len(result["repeats"]) == 5
    assert result["reference_sha256"] == result["first"]["sha256"]


def test_clone_benchmark_rejects_silence(tmp_path):
    import numpy as np
    import soundfile as sf

    from scripts.benchmark_clone import measure

    path = tmp_path / "silent.wav"
    sf.write(path, np.zeros(16000), 16000)
    with pytest.raises(ValueError, match="non-silent"):
        measure(path, 0.25)
