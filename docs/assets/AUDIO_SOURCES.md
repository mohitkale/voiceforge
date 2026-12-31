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

## Public listening samples

The [listening gallery](https://mohitkale.github.io/voiceforge/) contains 231 mono PCM16 WAVs
from the saved Colab sessions. Each file matches a SHA-256 in the
[first benchmark](../benchmarks/colab-speech.json), [bilingual follow-up](../benchmarks/colab-bilingual.json),
[checkpoint comparison](../benchmarks/voxcpm2-revisions.json), [conversation study](../benchmarks/colab-conversations.json)
[Gully Radio measurements](../benchmarks/colab-showcase.json) or [stadium study](../benchmarks/colab-stadium.json). The sample table in the
player contains the original input, device, voice or synthetic reference,
duration, sample rate and available transcripts. Waveforms show peak levels
relative to each file. The earlier studies include the original WAVs with pronunciation
mistakes. The separately labelled 320 ms takes shorten long internal quiet gaps.
The player reuses a file when a new render matches its SHA-256. No speaker upload, private notebook, model weights or API key is
included.

The [conversation study](../CONVERSATIONS.md) uses ten synthetic Svara and
Kokoro clips already in the gallery as audio references for VoxCPM2 `9454c2d`.
It adds 15 six-turn conversations, three shorter edits of the same speech and
eight single-pass voice notes, including a second seed for Hindi. The notebook assembles and downsamples the WAVs
from 48 to 24 kHz. Turn metadata includes hashes of each reference and raw
generation. Regional instructions describe the requested delivery.

[Stadium and comedy](../STADIUM.md) adds 29 WAVs. VoxCPM2 uses the Svara Hindi
references from the earlier gallery. Svara v1 generated the nine dialogues and
the original commentary used in 18 regional edits. All voices are synthetic.

The stadium bed uses three public-domain PDSounds recordings from Wikimedia
Commons, [Clapping hurray](https://commons.wikimedia.org/wiki/File:Clapping_hurray.ogg)
and [Hurray](https://commons.wikimedia.org/wiki/File:Hurray.ogg) by starlite, and
[Slow starting applause](https://commons.wikimedia.org/wiki/File:Slow_starting_applause.ogg)
by stephan. The notebook layers filtered, time-shifted portions of those recordings
and synthesizes the bat impact. No match broadcast or music is included.

[Gully Radio](../SHOWCASE.md) adds three original Hindi sketches, four delivery
checks and 18 regional cricket calls. VoxCPM2 uses synthetic gallery references.
[Kenpath Svara v1](https://huggingface.co/kenpath/svara-tts-v1/tree/db8a02fc1e4eab827ff6dda5bed3b56d4d2dd51e)
uses male and female presets with the [SNAC decoder](https://huggingface.co/hubertsiuzdak/snac_24khz/tree/d73ad176a12188fcf4f360ba3bf2c2fbbe8f58ec).
The kitchen sketch quotes the short [meme question](https://indianexpress.com/article/trending/trending-in-india/kokilaben-rap-memes-spoof-video-6571117/).
The remaining dialogue is original. The film link goes to Panorama Studios.
No actor recording, film soundtrack or celebrity voice clone is included.

| Source | Configuration |
|---|---|
| [Resemble AI Chatterbox Multilingual V3](https://huggingface.co/ResembleAI/chatterbox/tree/5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18) | English and Hindi, 24 kHz, [V3 loader](https://github.com/resemble-ai/chatterbox/commit/3f35dfc8fbe63e5b29793289dc68f1875bb317a5), standard and adjusted guidance. |
| [OpenBMB VoxCPM2](https://huggingface.co/openbmb/VoxCPM2/tree/7936080b41163874f38610f46f438e2c0757f9fd) | English and Hindi, 48 kHz, 10 inference steps, guidance 2, no denoiser. The [comparison](../VOXCPM2.md) also includes the earlier [snapshot](https://huggingface.co/openbmb/VoxCPM2/tree/9454c2d374038929bb93af51020a36474ca0457d). |
| [Resemble AI Chatterbox Turbo](https://huggingface.co/ResembleAI/chatterbox-turbo/tree/749d1c1a46eb10492095d68fbcf55691ccf137cd) | English comparison, 24 kHz. The raw price and birch-canoe takes repeat synthetic reference speech. |
| [k2-fsa OmniVoice](https://huggingface.co/k2-fsa/OmniVoice/tree/3fc979d1cd72492cd679c5ac2611e0d7ac047ba1) | English and Hindi, 24 kHz, transcript supplied. Research demonstration with [noncommercial model weights](https://huggingface.co/k2-fsa/OmniVoice#license). See also the [audio tokenizer terms](https://huggingface.co/k2-fsa/OmniVoice/blob/main/audio_tokenizer/LICENSE). |
| [Kenpath Svara v1](https://huggingface.co/kenpath/svara-tts-v1) | T4, FP16, SNAC 24 kHz. Indian English, Hindi and a separate Bhojpuri sample. Style tags describe inputs. |
| [Hexgrad Kokoro](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md) | CPU, [Kokoro ONNX v1.0](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0). Two American, two British and four Hindi presets. |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | CPU, [en_US-ljspeech-medium](https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/ljspeech/medium). |
| Qwen3-TTS Base · [0.6B](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base) and [1.7B](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base) | Synthetic reference. CPU past-tense pair and T4 price comparisons. |
| [MyShell OpenVoice V2](https://github.com/myshell-ai/OpenVoice) with [YourTTS](https://github.com/Edresson/YourTTS) | VoiceForge adapter, Coqui 0.27.5, CPU and synthetic reference. |
| [SWivid F5-TTS](https://huggingface.co/SWivid/F5-TTS) | v1 Base with Vocos on T4. The aligned take omits one repetition from the transcript to match F5's retained audio. |

These are research and listening examples. Review the [engine and weight terms](../ENGINE_LICENSING.md)
before reuse, particularly the restrictions on YourTTS and F5 pretrained weights.
The repository's software licence does not grant additional rights to third-party models or voices.

### Offline playback

Download the repository ZIP and open `docs/listen/index.html` after extracting it.
Keep the sibling `audio/` directory intact. There is no server, analytics or autoplay.
For a single HTML download, select **Use GitHub audio** to load WAVs from this
repository's main branch as you play them. An internet connection is needed in that mode.

[Reproduce the speech comparisons](../SPEECH_COMPARISON.md) · [Capture Studio](../DEMO_CAPTURE.md)


## GPU comparison

The 40 unedited WAVs in [the GPU comparison](../listen/gpu/) use the same
synthetic English fixture as the Colab checkpoint test. Both sets use
openbmb/VoxCPM2, with weights pinned to `9454c2d` and `7936080`. The
[manifest](../listen/gpu/results.json) pairs each new 48 kHz WAV with a
[Colab gallery file](../listen/audio/) and records the SHA-256 hashes of
the audio, reference and model files. See [the test protocol](../VOXCPM2.md#gpu-comparison).
