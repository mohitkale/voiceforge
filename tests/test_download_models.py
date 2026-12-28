import json
import sys
from pathlib import Path
from types import SimpleNamespace

from app.config import Settings
from app.providers.registry import VOXCPM2_REVISION
from scripts import download_models


def test_list_mode_reports_manifests_without_running_downloads(monkeypatch, capsys):
    def fail() -> None:
        raise AssertionError("download function must not run in --list mode")

    monkeypatch.setattr(download_models, "ENGINES", {"voxcpm2": fail})
    monkeypatch.setattr("sys.argv", ["download_models.py", "--list"])

    download_models.main()

    output = capsys.readouterr().out
    assert "voxcpm2: experimental" in output
    assert f"openbmb/VoxCPM2@{VOXCPM2_REVISION}" in output


def test_voxcpm2_download_matches_the_auditioned_snapshot(monkeypatch, tmp_path):
    path = Path(__file__).resolve().parents[1] / "docs/benchmarks/voxcpm2-revisions.json"
    report = json.loads(path.read_text())
    calls = []
    hub = SimpleNamespace(snapshot_download=lambda **kwargs: calls.append(kwargs))
    monkeypatch.setitem(sys.modules, "huggingface_hub", hub)
    settings = Settings(voxcpm2_model_dir=tmp_path)
    monkeypatch.setattr(download_models, "get_settings", lambda: settings)
    download_models.download_voxcpm2()
    assert len(calls) == 1
    assert calls[0]["revision"] == report["revisions"][report["selected"]]
    assert calls[0]["revision"] == settings.voxcpm2_model_revision
    assert calls[0]["repo_id"] == "openbmb/VoxCPM2"
    assert calls[0]["local_dir"] == str(tmp_path)
    assert calls[0]["allow_patterns"] == ["*.json", "model.safetensors", "audiovae.pth"]
