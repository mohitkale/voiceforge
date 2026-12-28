# Studio captures and audio sources

The [synthetic English fixture](../../scripts/fixtures/f5_reference_en.wav) is
15.264 seconds of 24 kHz mono PCM16 speech. [NOTICE](../../NOTICE.md#test-fixture-audio)
identifies it as synthesized speech. It contains no recording of a real person.

The browser tests ran on Google Colab against private loopback instances of
VoiceForge 0.3.1. Each started with an empty voice list. Both used OpenVoice V2
with YourTTS and the sentence “The birch canoe slid on the smooth planks.”

| Asset | What the capture shows |
|---|---|
| [Studio](voiceforge-studio.png) | Full Studio after Chromium played a synthesized WAV. |
| [Reference](reference.png) | The synthetic fixture selected with consent checked. |
| [Engine and log](clone.png) | OpenVoice selected, clone ready and a WAV returned. A second capture used a taller viewport to include the log. |
| [Playback](synthesis.png) | The ready voice, entered prompt and the player at the end. |
| [Timing chart](colab-openvoice.svg) | Request times and output lengths from the [six API observations](../benchmarks/colab-openvoice.json). |

The browser captures are separate from the timed API requests. Voice IDs, durations
and WAV sizes can differ between runs. The two ready flags represent dependency
checks for OpenVoice and XTTS. Only OpenVoice generated speech in this experiment.

The repository contains the test fixture, pictures, scores and WAV hashes.
The generated recordings, model weights, runtime database and credentials stay out
of Git. Review [model terms](../ENGINE_LICENSING.md) before using any outputs.
See the [capture procedure](../DEMO_CAPTURE.md) to repeat the workflow.
