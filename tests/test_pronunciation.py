import pytest

from app.engines.registry import get_engine
from app.pronunciation import apply_pronunciations
from tests.test_synth_api import _create_ready_voice


def test_literal_longest_match_no_cascade():
    hints = {"Dr.": "Drive", "Dr. Lee": "Doctor Lee", "Doctor": "Prof", "C++": "C plus plus"}
    assert apply_pronunciations("Dr. Lee uses C++.", hints) == "Doctor Lee uses C plus plus."


def test_boundaries_and_case():
    assert apply_pronunciations("US bus us US2", {"US": "U S"}) == "U S bus us US2"
    text = "3 13 3.5 1,300 1.3 3,000 3."
    assert apply_pronunciations(text, {"3": "three"}) == "three 13 3.5 1,300 1.3 3,000 three."


def test_synthesis_uses_spoken_text_once(client, monkeypatch):
    voice = _create_ready_voice(client)
    engine = get_engine(voice["engineId"])
    original = engine.synthesize
    received = []

    async def record(voice_id, artifact, text, opts):
        received.append(text)
        return await original(voice_id, artifact, text, opts)

    monkeypatch.setattr(engine, "synthesize", record)
    raw = "Dr. Lee paid $12.50 for 3 blue pens."
    hints = {"Dr. Lee": "Doctor Lee", "$12.50": "twelve dollars and fifty cents", "3": "three"}
    body = {"voiceId": voice["id"], "text": raw}
    response = client.post("/v1/synthesize", json={**body, "pronunciations": hints})
    assert response.status_code == 200
    assert client.post("/v1/synthesize", json=body).status_code == 200
    assert received == ["Doctor Lee paid twelve dollars and fifty cents for three blue pens.", raw]


@pytest.mark.parametrize(
    "hints",
    [
        {"": "x"},
        {"a": " "},
        {"x": "y" * 201},
        {"a" * 101: "x"},
        {" trailing ": "trim"},
        {str(i): "test" for i in range(33)},
    ],
)
def test_invalid_hints(client, hints):
    payload = {"voiceId": "unused", "text": "test", "pronunciations": hints}
    assert client.post("/v1/synthesize", json=payload).status_code == 422


def test_bounded_expansion(client, settings, monkeypatch):
    monkeypatch.setattr(settings, "max_synth_chars", 5)
    payload = {"voiceId": "unused", "text": "A B", "pronunciations": {"A": "alpha"}}
    assert client.post("/v1/synthesize", json=payload).status_code == 422


def test_keep_hindi_syllables_intact():
    text = "कल कलाकार से मिलें। नमस्ते!"
    hints = {"कल": "बीते दिन", "ते": "गलत", "मिल": "गलत"}
    assert apply_pronunciations(text, hints) == "बीते दिन कलाकार से मिलें। नमस्ते!"
    assert apply_pronunciations("डॉ. ली", {"डॉ.": "डॉक्टर"}) == "डॉक्टर ली"


def test_joiners_and_accents_do_not_create_word_boundaries():
    text = "Cafe\u0301 क्\u200dष"
    assert apply_pronunciations(text, {"Cafe": "coffee", "ष": "sha"}) == text
