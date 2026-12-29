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
TALKS = BENCHMARK.with_name("colab-conversations.json")
SHOW = BENCHMARK.with_name("colab-showcase.json")
LIVE = BENCHMARK.with_name("colab-stadium.json")
PUBLIC_ROOMS = {"showcase", "match-day", "direction"}
REGIONS = {
    "Telugu", "Tamil", "Kannada", "Marathi", "Bengali",
    "Bhojpuri", "Gujarati", "Malayalam", "Punjabi",
}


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
    talks = json.loads(TALKS.read_text(encoding="utf-8"))
    recordings = {row["file"]: row for row in talks["rows"]}
    show = json.loads(SHOW.read_text(encoding="utf-8"))
    live = json.loads(LIVE.read_text(encoding="utf-8"))
    broadcasts = {item["file"]: item for item in live["rows"]}
    episodes = {item["file"]: item for item in show["rows"]}
    files = set()
    seen = set()
    for group in _catalog():
        assert group["language"] in REGIONS | {"Hindi", "English", "Hinglish"}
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
            if clip.get("production"):
                item = broadcasts[name]
                device, record = "t4", {
                    **item,
                    "text": item.get("text") or " ".join(t["text"] for t in item["turns"]),
                    "rate": item["hz"],
                }
                assert group["engine"] == item["engine"]
                assert clip["revision"] == live["revisions"][item["engine"]][:12]
                assert clip["sha256"] == item["sha256"]
                assert clip["peaks"] == item["peaks"]
                assert clip.get("runtime") == item.get("runtime")
            elif "room" in group:
                item = episodes[name]
                device, record = "t4", {
                    **item,
                    "text": " ".join(t["text"] for t in item["turns"]),
                    "rate": item["hz"],
                }
                assert item["engine"] == group["engine"]
                assert clip["revision"] == show["revisions"][item["engine"]][:12]
                for field in ("sha256", "runtime", "peaks", "gaps"):
                    assert clip[field] == item[field]
                if item["engine"] == "Svara":
                    t = item["turns"][0]
                    assert t["ended"] and clip["seed"] == t["seed"]
                    assert clip["label"] == t["voice"]
                    assert clip.get("trim", 0) == item["leading_trim_ms"]
                    if item["leading_trim_ms"]:
                        assert item["raw_sha256"] != item["sha256"]
                    else:
                        assert item["raw_sha256"] == item["sha256"]
                    assert list(clip["asr"].values()) == [t["transcript"]]
                else:
                    assert clip.get("errorRate") == item.get("error_rate")
                    for cue, t in zip(clip["turns"], item["turns"], strict=True):
                        for k, v in cue.items():
                            if k not in {"role", "speaker", "translation"}:
                                assert t[k] == v
                        if group["room"] == "showcase":
                            assert cue["translation"]
            elif "turns" in clip:
                source = recordings[name]
                device, record = "t4", {
                    **source,
                    "text": " ".join(t["text"] for t in source["turns"]),
                    "rate": source["hz"],
                }
                assert record["sha256"] == clip["sha256"]
                assert clip["revision"] == talks["revision"][:12]
                assert clip["runtime"] == record["runtime"]
                assert clip["peaks"] == record["peaks"]
                assert clip["gaps"] == record["gaps"]
                assert clip.get("errorRate") == record.get("error_rate")
                assert len(clip["turns"]) == (6 if group["series"] == "dialogue" else 1)
                for cue, turn in zip(clip["turns"], record["turns"], strict=True):
                    assert cue["speaker"]
                    assert all(v == turn[k] for k, v in cue.items() if k != "speaker")
            elif "trial" in clip:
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
    assert set(recordings) == {
        c["file"] for g in _catalog() if "series" in g for c in g["clips"]
    }
    assert set(episodes) == {
        c["file"] for g in _catalog() if g.get("room") in PUBLIC_ROOMS for c in g["clips"]
    }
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
    modes = {"compare-voices", "weights", "pauses", "expression", "conversations", "voice-notes"}
    modes.update(PUBLIC_ROOMS | {"stadium", "comedy"})
    assert all(f'href="#{mode}"' in html for mode in modes)
    assert linked == {slug for slug, _, _ in routes} | modes | {"monologue"}
    assert 'id="monologue"' in html
    assert '<iframe' not in html
    assert 'youtube-nocookie.com/embed/HrVkN4hONcA' in html
    assert 'youtube.com/watch?v=HrVkN4hONcA' in html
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


def test_conversation_cues_and_comparisons():
    report = json.loads(TALKS.read_text(encoding="utf-8"))
    takes = {item["file"]: item for item in report["rows"]}
    assert len(takes) == len(report["rows"]) == 26
    assert {t["language"] for t in takes.values()} == {"en", "hi", "mix", "spell"}
    pairs = [g for g in _catalog() if "series" in g]
    routes = {
        ("voice-notes" if g["series"] == "note" else "conversations") + "/" + g["slug"]
        for g in pairs
    }
    assert len(routes) == len(pairs) == 16
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    routes.update(g["room"] + "/" + g["slug"] for g in _catalog() if "room" in g)
    linked = re.findall(r"voiceforge/#([a-z-]+/[a-z-]+)\)", readme)
    assert linked and set(linked) <= routes
    for name, item in takes.items():
        turns = item["turns"]
        assert turns[0]["start"] == 0
        assert turns[-1]["end"] == item["seconds"]
        assert len(turns) == (1 if name.startswith("note-") else 6)
        assert len({turn["voice"] for turn in turns}) == min(2, len(turns))
        for i, turn in enumerate(turns):
            assert turn["turn"] == i
            assert turn["voice"] == turns[i % 2]["voice"]
            assert turn["start"] < turn["end"]
            if i:
                assert turns[i - 1]["end"] < turn["start"]
            ref = AUDIO / (turn["voice"] + ".wav")
            assert hashlib.sha256(ref.read_bytes()).hexdigest() == turn["reference_sha256"]
        if name.endswith("-retry.wav"):
            original = takes[name.replace("-retry.wav", ".wav")]["turns"][0]
            assert original["seed"] == 42 and turns[0]["seed"] == 43
            for field in ("voice", "reference_sha256", "text", "style"):
                assert turns[0][field] == original[field]
        if name.startswith("quick-"):
            raw = takes[name.replace("quick-", "talk-")]["turns"]
            assert [t["raw_sha256"] for t in turns] == [t["raw_sha256"] for t in raw]
    for group in pairs:
        files = [c["file"] for c in group["clips"]]
        if "referenceTake" in group:
            files.insert(0, group["referenceTake"])
        a, b = (takes[name] for name in files)
        if b["language"] == "spell":
            assert a["language"] == "mix"
        else:
            assert a["language"] == b["language"]
            assert [t["text"] for t in a["turns"]] == [t["text"] for t in b["turns"]]
        assert [t["seed"] for t in a["turns"]] == [t["seed"] for t in b["turns"]]
        if a["region"]:
            assert a["region"] != b["region"]
            assert [t["voice"] for t in a["turns"]] == [t["voice"] for t in b["turns"]]


def test_showcase_cues_and_delivery_controls():
    episodes = [g for g in _catalog() if g.get("room") in PUBLIC_ROOMS]
    results = json.loads(SHOW.read_text(encoding="utf-8"))
    records = {item["file"]: item for item in results["rows"]}
    assert len(records) == len(results["rows"]) == 25
    assert sum(len(r["turns"]) for r in records.values()) == 37
    assert len({(g["room"], g["slug"]) for g in episodes}) == len(episodes) == 14
    studio = (ROOT / "app/static/index.html").read_text(encoding="utf-8")
    for item in records.values():
        turns = item["turns"]
        assert turns[0]["start"] == 0
        assert turns[-1]["end"] == item["seconds"]
        for i, t in enumerate(turns):
            assert 0 <= t["start"] < t["end"] <= item["seconds"]
            if i:
                assert turns[i - 1]["end"] < t["start"]
            if "reference_sha256" in t:
                ref = AUDIO / (t["voice"] + ".wav")
                assert hashlib.sha256(ref.read_bytes()).hexdigest() == t["reference_sha256"]
    for g in episodes:
        if g["room"] == "showcase":
            assert len(g["clips"]) == 1
            lines = g["clips"][0]["turns"]
            assert len(lines) == {"last-ball": 5, "rasode": 4, "goa": 6}[g["slug"]]
            if g["slug"] == "goa":
                assert len({t["speaker"] for t in lines}) == 1
                assert all(t["role"] == "Male" for t in lines)
            continue
        a, b = [records[c["file"]]["turns"][0] for c in g["clips"]]
        assert a["text"] == b["text"]
        if g["room"] == "direction":
            for field in ("reference_sha256", "seed", "voice"):
                assert a[field] == b[field]
            assert a["style"] != b["style"]
            for t in [a, b]:
                assert t["style"] in studio
        else:
            assert g["native"] and g["translation"]
            assert [a["voice"], b["voice"]] == ["Female", "Male"]
            assert all(records[c["file"]]["language"] == g["lang"] for c in g["clips"])
    assert {g["language"] for g in episodes if g["room"] == "match-day"} == REGIONS


def test_live_commentary_and_sketches():
    data = json.loads(LIVE.read_text(encoding="utf-8"))
    records = {row["file"]: row for row in data["rows"]}
    assert len(records) == len(data["rows"]) == 29
    groups = [g for g in _catalog() if g.get("room") in {"stadium", "comedy"}]
    assert len(groups) == len({(g["room"], g["slug"]) for g in groups}) == 19
    assert {g["language"] for g in groups if g["room"] == "comedy"} == REGIONS
    assert {g["language"] for g in groups if g["room"] == "stadium"} == REGIONS | {"Hindi"}
    assert {clip["file"] for g in groups for clip in g["clips"]} == set(records)
    for group in groups:
        clips = group["clips"]
        if group["room"] == "comedy":
            assert len(clips) == 1 and len(clips[0]["turns"]) in (3, 4)
        else:
            assert len(clips) == 2
            assert clips[0]["prompt"] == clips[1]["prompt"]
            if group["lang"] == "hi":
                assert [c["label"] for c in clips] == ["Stadium", "Booth"]
                assert clips[0]["seconds"] == clips[1]["seconds"]
                for i, j in zip(clips[0]["turns"], clips[1]["turns"], strict=True):
                    assert i["start"] == j["start"] and i["end"] == j["end"]
            else:
                assert [c["label"] for c in clips] == ["Female", "Male"]
        for clip in clips:
            row = records[clip["file"]]
            assert row["language"] == group["lang"]
            assert row["clipped"] == 0 and row["peak_dbfs"] < 0
            if "source" in row:
                assert 0 < clip["impact"] < clip["six"] < clip["seconds"]
                source = AUDIO / row["source"]
                assert hashlib.sha256(source.read_bytes()).hexdigest() == row["source_sha256"]
            end = 0
            for t, cue in zip(row.get("turns", []), clip.get("turns", []), strict=True):
                assert end <= t["start"] < t["end"] <= clip["seconds"]
                end = t["end"]
                assert t["translation"] and t.get("ended", True)
                for field in ("text", "translation", "start", "end", "seed", "style", "transcript"):
                    assert t[field] == cue[field]
                if "reference_sha256" in t:
                    path = AUDIO / (t["voice"] + ".wav")
                    assert hashlib.sha256(path.read_bytes()).hexdigest() == t["reference_sha256"]
