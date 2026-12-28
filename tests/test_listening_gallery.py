"""Keep public VoiceForge clips tied to the actual hosted benchmark renders."""

import hashlib
import json
import re
import wave
from pathlib import Path

from app.engines import registry

ROOT = Path(__file__).resolve().parents[1]
PLAYER = ROOT / "docs" / "listen"
AUDIO = PLAYER / "audio"
BENCHMARK = ROOT / "docs" / "benchmarks" / "colab-speech.json"
BILINGUAL = BENCHMARK.with_name("colab-bilingual.json")
REVISIONS = BENCHMARK.with_name("voxcpm2-revisions.json")


def _catalog():
    html = (PLAYER / "index.html").read_text(encoding="utf-8")
    start = '<script id="catalog" type="application/json">'
    assert html.count(start) == 1
    return json.loads(html.split(start, 1)[1].split("</script>", 1)[0])


def test_gallery_uses_verified_audio_and_metadata():
    benchmark = json.loads(BENCHMARK.read_text(encoding="utf-8"))
    records = {
        row["sha256"]: (device, row)
        for device in ("cpu", "t4")
        for section in ("rows", "voices", "presets", "clarity")
        for row in benchmark[device].get(section, [])
    }
    bilingual = json.loads(BILINGUAL.read_text(encoding="utf-8"))
    records.update({row["sha256"]: ("t4", row) for row in bilingual["rows"]})
    revisions = json.loads(REVISIONS.read_text(encoding="utf-8"))
    trial_files = {}
    for row in revisions["rows"] + revisions["followup"]:
        trial_files[row["file"]] = row
        if "paced" in row:
            paced = row["paced"]
            trial_files[paced["file"]] = {**row, **paced, "source": row["file"]}
    files = set()
    seen = set()
    for group in _catalog():
        assert group["language"] in {"Hindi", "English", "Bhojpuri"}
        assert 1 <= len(group["clips"]) <= 2
        for clip in group["clips"]:
            name = clip["file"]
            assert re.fullmatch(r"[a-z0-9-]+\.wav", name)
            # A deterministic rerender can share its WAV with the earlier Colab run.
            key = (name, clip.get("trial"))
            assert key not in seen
            seen.add(key)
            files.add(name)
            path = AUDIO / name
            assert hashlib.sha256(path.read_bytes()).hexdigest() == clip["sha256"]
            if "trial" in clip:
                device, record = "t4", trial_files[name]
                assert clip["sha256"] == record["sha256"]
                assert clip["revision"] == revisions["revisions"][record["model"]][:12]
                assert clip["gaps"] == record["gaps_ms"]
                assert clip["peaks"] == record["peaks"]
                assert clip["input"] == record["input"]
                assert clip["runtime"] == record["runtime"]
                assert clip["asr"] == {"Whisper " + k: v for k, v in record["asr"].items()}
                assert clip.get("source") == record.get("source")
                metric, model = (
                    ("wer", "base.en") if record["language"] == "en" else ("cer", "large-v3-turbo")
                )
                assert abs(clip[metric] - record["error"][model] * 100) < 0.051
            else:
                device, record = records[clip["sha256"]]
            assert clip["device"] == {"cpu": "2 vCPU", "t4": "Tesla T4"}[device]
            assert clip["prompt"] == record["text"]
            assert clip["seconds"] == record.get("duration", record.get("seconds"))
            assert clip["hz"] == record["rate"]
            assert len(clip["peaks"]) == 100 and all(0 < n < 40 for n in clip["peaks"])
            if "spoken_wer" in record:
                assert clip["wer"] == round(record["spoken_wer"] * 100, 1)
            if "case" in clip:
                assert record["id"] == clip["case"]
                assert clip["cosine"] == record["cosine"]
                assert clip["runtime"] == record["runtime"]
                assert clip["input"] == record["input"]
                assert clip["asr"] == {"Whisper " + k: v for k, v in record["asr"].items()}
                assert clip["revision"] == bilingual["models"][record["engine"]][1][:12]
                if "cer" in record:
                    assert clip["cer"] == round(record["cer"]["large-v3-turbo"] * 100, 1)
            with wave.open(str(path)) as audio:
                assert audio.getnchannels() == 1 and audio.getsampwidth() == 2
                assert audio.getframerate() == clip["hz"]
                assert abs(audio.getnframes() / clip["hz"] - clip["seconds"]) < 0.001
    assert {name for name, trial in seen if trial} == set(trial_files)
    assert files and files == {p.name for p in AUDIO.glob("*.wav")}


def test_readme_samples_link_to_the_gallery():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    links = re.findall(r"/docs/listen/audio/([a-z0-9-]+\.wav)", readme)
    assert links
    for name in links:
        assert (AUDIO / name).is_file()


def test_readme_covers_registered_engines():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    section = readme.split("## Supported engines", 1)[1].split("\n## ", 1)[0]
    listed_ids = re.findall(r"^\| [^|]+ \| `([a-z0-9-]+)` \|", section, re.MULTILINE)
    # conftest registers additional test doubles in the same registry.
    adapters = [
        key
        for key, factory in registry._FACTORIES.items()
        if factory.__module__.startswith("app.engines.")
    ]
    assert adapters and sorted(listed_ids) == sorted(adapters)


def test_readme_model_links_match_the_player_and_recordings():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    url = "https://mohitkale.github.io/voiceforge/"
    assert f"]({url})" in readme
    linked = set(re.findall(re.escape(url) + r"#([a-z0-9-]+)\)", readme))
    html = (PLAYER / "index.html").read_text(encoding="utf-8")
    routes = re.findall(
        r'<a href="#([a-z0-9-]+)" data-engine="([^"]+)"(?: data-model="([^"]+)")?>', html
    )
    assert "compare-voices" in linked and 'href="#compare-voices"' in html
    modes = {"compare-voices", "weights", "pauses", "expression"}
    assert all(f'href="#{mode}"' in html for mode in modes)
    assert linked == {slug for slug, _, _ in routes} | modes
    groups = _catalog()
    families = {engine for _, engine, model in routes if not model}
    assert families == {group["engine"] for group in groups}
    for _, engine, model in routes:
        matches = [g for g in groups if g["engine"] == engine]
        if model:
            assert any(all(c["model"] == model for c in g["clips"]) for g in matches)


def test_bilingual_pairs_share_prompts_and_reference():
    records = json.loads(BILINGUAL.read_text(encoding="utf-8"))
    groups = _catalog()
    cases = {}
    for engine in ("Chatterbox", "VoxCPM2"):
        clips = [
            c for g in groups if g["engine"] == engine for c in g["clips"] if "case" in c
        ]
        if engine == "Chatterbox":
            extra = [c for c in clips if c["case"].endswith("-cfg0")]
            assert len(extra) == 6
            clips = [c for c in clips if c not in extra]
            for take in extra:
                source = next(c for c in clips if c["case"] == take["case"].removesuffix("-cfg0"))
                assert take["prompt"] == source["prompt"]
        cases[engine] = {
            c["case"]: (c["prompt"], c["seed"], c["voice"]) for c in clips
        }
        assert len(cases[engine]) == len(clips) == 18
    assert cases["Chatterbox"] == cases["VoxCPM2"]
    assert {"hi", "hi-style", "won", "won-style", "raw", "spoken"} <= cases["Chatterbox"].keys()
    assert {c["sha256"] for g in groups for c in g["clips"] if "case" in c} == {
        r["sha256"] for r in records["rows"]
    }
    fixture = ROOT / "scripts" / "fixtures" / "f5_reference_en.wav"
    assert hashlib.sha256(fixture.read_bytes()).hexdigest() == records["reference_sha256"]


def test_matched_checkpoints_and_styles():
    data = json.loads(REVISIONS.read_text(encoding="utf-8"))
    fixture = ROOT / "scripts/fixtures/f5_reference_en.wav"
    assert hashlib.sha256(fixture.read_bytes()).hexdigest() == data["reference_sha256"]
    weights = {g["promptId"]: g for g in _catalog() if g.get("trial") == "weights"}
    assert len(weights) == 20
    assert sum(name.endswith("-guided") for name in weights) == 6
    studio = (ROOT / "app/static/index.html").read_text(encoding="utf-8")
    for name, group in weights.items():
        a, b = group["clips"]
        assert a["revision"] != b["revision"]
        assert a["seed"] == b["seed"] == data["seed"]
        assert a["input"] == b["input"]
        assert a["prompt"] == b["prompt"]
        if name.endswith("-guided"):
            neutral = weights[name.removesuffix("-guided")]
            assert a["prompt"] == neutral["clips"][0]["prompt"]
            assert a["style"] == b["style"] and a["style"] in studio
