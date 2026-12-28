# Capture a VoiceForge demo

Use an isolated VoiceForge instance with an empty voice list. This walkthrough
uses only the project's [synthetic fixture](../scripts/fixtures/f5_reference_en.wav).
Keep tokens, voice recordings, caches and the database out of screenshots and Git.

## Studio walkthrough

| 1. Select a reference | 2. Clone with OpenVoice | 3. Synthesize and listen |
|---|---|---|
| [![Synthetic WAV selected with consent checked](assets/reference.png)](assets/reference.png) | [![OpenVoice selection and log showing clone ready](assets/clone.png)](assets/clone.png) | [![The ready synthetic voice and completed audio player](assets/synthesis.png)](assets/synthesis.png) |
| Choose English, the instant tier and the fixture. Confirm permission. | Choose OpenVoice V2 and click **Clone voice**. Wait for the ready state. | Enter the sentence below, click **Synthesize** and check playback. |

> The birch canoe slid on the smooth planks.

[View the complete Studio capture](assets/voiceforge-studio.png) ·
[Check the sources](assets/AUDIO_SOURCES.md)

## Repeat the browser test

Run these commands on the same test machine as VoiceForge. The server must listen
on loopback, with OpenVoice available. Use the port mapped to the host. If the
server requires a token, supply it through the process environment. The script
keeps the token out of the form and refuses to capture an existing voice library.

```bash
uv venv --python 3.12 /tmp/vf-capture
uv pip install --python /tmp/vf-capture/bin/python playwright==1.66.1
/tmp/vf-capture/bin/python -m playwright install --with-deps --only-shell chromium
/tmp/vf-capture/bin/python scripts/capture_studio.py --port 8089 --output /tmp/vf-screens
```

The test verifies the WAV header and waits for the browser player to finish.
It then deletes its demo voice. Inspect all four PNGs before publishing.
A server that needs a long first download should cache both models before capture.

## Capture an API sample

Use a client environment with HTTPX and the VoiceForge development dependencies.
The smoke command keeps its voice in the test instance. Use a disposable database
or remove that voice in Studio when finished.

```bash
python scripts/e2e_smoke_test.py --engine openvoice-v2 \
  --reference-wav scripts/fixtures/f5_reference_en.wav \
  --text "The birch canoe slid on the smooth planks." \
  --output-wav /tmp/voiceforge-demo/openvoice-v2.wav
```

For comparable timings, use the [six-request benchmark](OPENVOICE_BENCHMARK.md).
It removes the test voice and stores every take. Record failures and missing
engines explicitly. Check [licences](ENGINE_LICENSING.md) before distributing
audio. Never substitute output from a different engine.
