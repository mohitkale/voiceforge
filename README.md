# VoiceForge

[![CI](https://github.com/mohitkale/voiceforge/actions/workflows/ci.yml/badge.svg)](https://github.com/mohitkale/voiceforge/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Clone a voice locally. Generate speech privately.**

**[▶ Listen to 231 voice samples](https://mohitkale.github.io/voiceforge/)** · [Supported engines](#supported-engines) · [First clone](docs/FIRST_CLONE.md) · [Latest benchmark](docs/STADIUM.md)

VoiceForge is a self-hosted voice cloning studio and API. Record or upload a
short sample, create a reusable voice and generate speech on your own hardware.
You can switch engines without changing how you call the API.

**Making a video?** [Try the Reel Studio gallery](https://mohitkale.github.io/reel-studio/gallery.html#try)
in your browser, then [connect your local VoiceForge server](docs/REEL_STUDIO.md)
to narrate a storyboard using a voice you have permission to use.

## Gully Radio

**[Watch Kartik Aaryan’s original monologue from *Pyaar Ka Punchnama*](https://mohitkale.github.io/voiceforge/#monologue)**
Choose **Watch here** to load “Rajat’s Rant” from [Panorama Studios on YouTube](https://www.youtube.com/watch?v=HrVkN4hONcA).
The film plays separately from the 231 synthetic voice samples.

**[▶ Six to win](https://mohitkale.github.io/voiceforge/#stadium/hindi)** · **[Play nine regional comedies](https://mohitkale.github.io/voiceforge/#comedy)** · [How we made them](docs/STADIUM.md) · [Replay on Colab](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/stadium.ipynb)

India need six from the last ball. Two synthetic Hindi commentators are on the mic.
Choose **Stadium** for the bat strike and cheering, or **Booth** for the same voices
in isolation. This is a fictional match.

For a change of pace, try the [Marathi vada pav order](https://mohitkale.github.io/voiceforge/#comedy/marathi)
or the [Malayalam Wi-Fi password](https://mohitkale.github.io/voiceforge/#comedy/malayalam).
Follow the English captions and tap a line to replay it.

| Language | With the crowd | Original voices | Comedy |
|---|---|---|---|
| తెలుగు · Telugu | [Stadium](https://mohitkale.github.io/voiceforge/#stadium/telugu) | [Clean call](https://mohitkale.github.io/voiceforge/#match-day/telugu) | [Sketch](https://mohitkale.github.io/voiceforge/#comedy/telugu) |
| தமிழ் · Tamil | [Stadium](https://mohitkale.github.io/voiceforge/#stadium/tamil) | [Clean call](https://mohitkale.github.io/voiceforge/#match-day/tamil) | [Sketch](https://mohitkale.github.io/voiceforge/#comedy/tamil) |
| ಕನ್ನಡ · Kannada | [Stadium](https://mohitkale.github.io/voiceforge/#stadium/kannada) | [Clean call](https://mohitkale.github.io/voiceforge/#match-day/kannada) | [Sketch](https://mohitkale.github.io/voiceforge/#comedy/kannada) |
| मराठी · Marathi | [Stadium](https://mohitkale.github.io/voiceforge/#stadium/marathi) | [Clean call](https://mohitkale.github.io/voiceforge/#match-day/marathi) | [Sketch](https://mohitkale.github.io/voiceforge/#comedy/marathi) |
| বাংলা · Bengali | [Stadium](https://mohitkale.github.io/voiceforge/#stadium/bengali) | [Clean call](https://mohitkale.github.io/voiceforge/#match-day/bengali) | [Sketch](https://mohitkale.github.io/voiceforge/#comedy/bengali) |
| भोजपुरी · Bhojpuri | [Stadium](https://mohitkale.github.io/voiceforge/#stadium/bhojpuri) | [Clean call](https://mohitkale.github.io/voiceforge/#match-day/bhojpuri) | [Sketch](https://mohitkale.github.io/voiceforge/#comedy/bhojpuri) |
| ગુજરાતી · Gujarati | [Stadium](https://mohitkale.github.io/voiceforge/#stadium/gujarati) | [Clean call](https://mohitkale.github.io/voiceforge/#match-day/gujarati) | [Sketch](https://mohitkale.github.io/voiceforge/#comedy/gujarati) |
| മലയാളം · Malayalam | [Stadium](https://mohitkale.github.io/voiceforge/#stadium/malayalam) | [Clean call](https://mohitkale.github.io/voiceforge/#match-day/malayalam) | [Sketch](https://mohitkale.github.io/voiceforge/#comedy/malayalam) |
| ਪੰਜਾਬੀ · Punjabi | [Stadium](https://mohitkale.github.io/voiceforge/#stadium/punjabi) | [Clean call](https://mohitkale.github.io/voiceforge/#match-day/punjabi) | [Sketch](https://mohitkale.github.io/voiceforge/#comedy/punjabi) |

The [stadium mixes](https://mohitkale.github.io/voiceforge/#stadium) use the original Svara calls with a quicker delivery and
timed effects. The comedy dialogue is new. Native-speaker feedback is welcome.

### Hindi sketches

**[▶ Play the sketches](https://mohitkale.github.io/voiceforge/#showcase)** · **[Cricket in nine languages](https://mohitkale.github.io/voiceforge/#match-day)** · [Studio notes](docs/SHOWCASE.md) · [Replay on Colab](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/showcase.ipynb)

Six to win. One ball left. Why is Sharma ji on his balcony?

| Listen | On the air |
|---|---|
| [The balcony catch](https://mohitkale.github.io/voiceforge/#showcase/last-ball) | Two commentators call the last ball of a neighbourhood cricket match. |
| [Rasode mein kaun tha?](https://mohitkale.github.io/voiceforge/#showcase/rasode) | A familiar question, a pressure cooker and a new punchline. |
| [The Goa group chat](https://mohitkale.github.io/voiceforge/#showcase/goa) | One friend plans a group holiday and accidentally starts a travel agency. |

Choose **Play all three** or tap a numbered line to jump ahead. English captions
follow the Hindi dialogue. **Copy link** shares the selected recording page.
The Goa sketch is an original script voiced by a synthetic speaker.

Try both commentators on the same last-ball call in
[తెలుగు · Telugu](https://mohitkale.github.io/voiceforge/#match-day/telugu),
[தமிழ் · Tamil](https://mohitkale.github.io/voiceforge/#match-day/tamil),
[ಕನ್ನಡ · Kannada](https://mohitkale.github.io/voiceforge/#match-day/kannada),
[मराठी · Marathi](https://mohitkale.github.io/voiceforge/#match-day/marathi),
[বাংলা · Bengali](https://mohitkale.github.io/voiceforge/#match-day/bengali),
[भोजपुरी · Bhojpuri](https://mohitkale.github.io/voiceforge/#match-day/bhojpuri),
[ગુજરાતી · Gujarati](https://mohitkale.github.io/voiceforge/#match-day/gujarati),
[മലയാളം · Malayalam](https://mohitkale.github.io/voiceforge/#match-day/malayalam)
or [ਪੰਜਾਬੀ · Punjabi](https://mohitkale.github.io/voiceforge/#match-day/punjabi).
These calls use Svara presets in the Colab notebook. Pronunciation still needs
native-speaker review.

## Supported engines

VoiceForge has **nine voice cloning integrations and one trained voice converter**.
See the [engine matrix](docs/ENGINES.md) for hardware, installation, verification
and licence details. On a running server, `GET /v1/engines` lists each adapter’s
capabilities and its `configured` and `ready` flags.

| Model | Engine ID | How it runs | Colab samples |
|---|---|---|---|
| [Qwen3-TTS Base](https://mohitkale.github.io/voiceforge/#qwen3-tts) | `qwen3-tts` | Local weights, GPU recommended | [1.7B](https://mohitkale.github.io/voiceforge/#qwen3-tts-1-7b) · [0.6B](https://mohitkale.github.io/voiceforge/#qwen3-tts-0-6b) |
| OpenVoice V2 | `openvoice-v2` | YourTTS + voice conversion, CPU verified | [Price and quantity](https://mohitkale.github.io/voiceforge/#openvoice-v2) |
| F5-TTS v1 | `f5-tts` | Reference transcript required, CPU verified | [Transcript alignment](https://mohitkale.github.io/voiceforge/#f5-tts) |
| [Chatterbox Multilingual V3](docs/ENGINES.md#chatterbox) | `chatterbox` | Separate worker, English and Hindi | [24 takes](https://mohitkale.github.io/voiceforge/#chatterbox) |
| XTTS-v2 | `xtts-v2` | CPU verified, non-commercial model | No sample yet |
| [VoxCPM2](docs/VOXCPM2.md) | `voxcpm2` | Opt-in worker, delivery and pause controls | [104 takes](https://mohitkale.github.io/voiceforge/#voxcpm2) |
| Fish Speech | `fish-speech` | Self-hosted HTTP sidecar | No sample yet |
| CosyVoice 3 | `cosyvoice-3` | Separate worker, GPU required | No sample yet |
| IndexTTS 2 | `indextts-2` | Separate worker, GPU required | No sample yet |
| RVC | `rvc` | Trained voice conversion, GPU required | No sample yet |

## Hear the conversations

**[Six-turn conversations](https://mohitkale.github.io/voiceforge/#conversations)** · **[Uninterrupted voice notes](https://mohitkale.github.io/voiceforge/#voice-notes)** · [Listening notes and measurements](docs/CONVERSATIONS.md) · [Run on Colab](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/conversations.ipynb)

Try **The family video** in Hinglish. Pick turn four, then switch A and B to hear
how the same question changes with the delivery. **Play A then B** starts both
scenes from the beginning. The full script lets you replay any line.

| Listen for | Example |
|---|---|
| English accents | The little bakery · [Indian English](https://mohitkale.github.io/voiceforge/#conversations/english-delivery) and [US vs UK](https://mohitkale.github.io/voiceforge/#conversations/english-us-uk) synthetic reference voices |
| Hindi expression | The blue bicycle · [two casts](https://mohitkale.github.io/voiceforge/#conversations/hindi-cast), [a change of mood](https://mohitkale.github.io/voiceforge/#conversations/hindi-delivery) and [shorter pauses](https://mohitkale.github.io/voiceforge/#conversations/hindi-timing) |
| Hinglish pronunciation | The family video · [mixed script vs Devanagari](https://mohitkale.github.io/voiceforge/#conversations/hinglish-spelling) and [faster replies](https://mohitkale.github.io/voiceforge/#conversations/hinglish-timing) |
| Regional prompts | Delhi vs Mumbai on identical lines in [Hindi](https://mohitkale.github.io/voiceforge/#conversations/hindi-regional) and [Hinglish](https://mohitkale.github.io/voiceforge/#conversations/hinglish-regional) |
| Continuity | [The old camera](https://mohitkale.github.io/voiceforge/#voice-notes/english), [the Shimla trip](https://mohitkale.github.io/voiceforge/#voice-notes/hindi-retry) and [the Goa photos](https://mohitkale.github.io/voiceforge/#voice-notes/hinglish) · one take per voice |

**Check the ending.** In the [first Hindi voice note](https://mohitkale.github.io/voiceforge/#voice-notes/hindi),
the male voice continues after the script ends. Whisper missed the extra speech.
Compare the [second seed](https://mohitkale.github.io/voiceforge/#voice-notes/hindi-retry) with the same words and voices.

These 26 recordings use VoxCPM2 and synthetic female and male references. The
conversations join separately generated lines. The voice notes test one long
generation. Delhi and Mumbai are **requested accents** awaiting local listener
review. The comparison leaves Studio defaults unchanged.

## Listen to the voices

**[Colab T4 vs Hostinger RTX 5090 · 40 audio pairs](https://mohitkale.github.io/voiceforge/gpu/)**

On the default VoxCPM2 checkpoint, the 5090 generated speech **3.35× faster**
by median real-time factor (2.31 → 0.69) across 13 neutral lines. The
[Hindi celebration](https://mohitkale.github.io/voiceforge/gpu/#original/joy)
still has a 1.08-second pause before चलो on both GPUs. English word error fell
from 1.79% to 0.00% on seven lines. Hindi character error rose from 2.59% to
3.60% on six lines. [See the measurements and limits](docs/VOXCPM2.md#gpu-comparison).

**[Expression](https://mohitkale.github.io/voiceforge/#expression)** · **[Before and after pause trimming](https://mohitkale.github.io/voiceforge/#pauses)** · **[VoxCPM2 checkpoints](https://mohitkale.github.io/voiceforge/#weights)** · [T4 results](docs/VOXCPM2.md) · [Run on Colab](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/voxcpm2_revisions.ipynb)

Start with “हम जीत गए। चलो, आज जश्न मनाते हैं।” Select **Play A then B**.
The pause before चलो drops from **1.08 to 0.32 seconds** without speeding up the words.
Try “We won” to compare neutral and excited deliveries.

**VoiceForge 0.4.0 keeps VoxCPM2 `9454c2d`.** On one Colab T4, the earlier and newer
weights tied at 1.79% English word error. Hindi character error was 2.59% versus
5.12% with Whisper large-v3-turbo on the unedited takes. Whisper small ranked
them the other way. The [report](docs/VOXCPM2.md) covers all 40 matched renders,
the four stronger delivery tests and how trimming affected recognition.

In Studio, try the [speaker consistency tests](https://mohitkale.github.io/voiceforge/#direction)
with a ready VoxCPM2 voice. Compare [Quiet delight](https://mohitkale.github.io/voiceforge/#direction/the-reveal)
with Excited, or [Clear question](https://mohitkale.github.io/voiceforge/#direction/the-bicycle) with Surprised.
Keep the seed fixed when comparing styles. To regenerate a line, select
**Use next seed** and synthesize again. The API accepts `"seed": 43` and
defaults to 42. Long pauses use a 320 ms target by default. **Brisk** uses 280 ms.
Choose **Keep original timing** or send `"pauseLimitMs": null` in `POST /v1/synthesize`
to preserve intentional breaks.

### Compare different engines

**[Chatterbox V3 vs VoxCPM2 · 18 matched pairs](https://mohitkale.github.io/voiceforge/#compare-voices)** · [English and Hindi results](docs/BILINGUAL_CLONING.md) · [Run on Colab](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/bilingual_cloning.ipynb)

VoxCPM2 had the lowest transcript error in the earlier four-model run. Its English mean was **2.5% word error** on five lines. Whisper large-v3-turbo measured **5.1% character error** on six Hindi lines. Listen for pacing and expression separately. The [four-model report](docs/BILINGUAL_CLONING.md) used the newer checkpoint and a different set of English prompts.

Try the Hindi question “अच्छा, तो आप कल सुबह आ रहे हैं?” in both voices. Then switch to English and listen for the price and quantity in the Dr. Lee test. All pairs use the same synthetic reference and seed. Style controls differ by engine.

**[Open the browser player](https://mohitkale.github.io/voiceforge/)** and choose a model. Select **Play A then B**
to hear the effect of a pronunciation hint, different speaker or change in style.
The player shows the prompt, model, hardware and timing for each take.
No download, account or VoiceForge installation is required.

The [cloning notebook](notebooks/bilingual_cloning.ipynb) and [voice lab](notebooks/voice_lab.ipynb) also tested these **notebook-only models** outside the VoiceForge API.

| Notebook model | What to listen for |
|---|---|
| [Chatterbox Turbo](https://mohitkale.github.io/voiceforge/#chatterbox-turbo) | English cloning. Two takes repeated the reference. Check the price and birch-canoe examples. |
| [OmniVoice](https://mohitkale.github.io/voiceforge/#omnivoice) | English and Hindi cloning with a reference transcript. **Noncommercial weights** |
| [Svara v1](https://mohitkale.github.io/voiceforge/#svara) | Regional comedy, stadium calls, surprise and joy in Hindi, Indian English and Hinglish |
| [Kokoro](https://mohitkale.github.io/voiceforge/#kokoro) | American and British English, four Hindi voices and a past-tense hint |
| [Piper](https://mohitkale.github.io/voiceforge/#piper) | LJSpeech reading “Dr. Lee” and a price |

All 231 recordings use synthetic voices. Stadium mixes also use public-domain crowd recordings. Cloning tests used an [English fixture](scripts/fixtures/f5_reference_en.wav)
or [synthetic voices from the gallery](docs/CONVERSATIONS.md#how-the-scenes-were-made).
Regional pronunciation and emotion still need listener review.
[Earlier Colab comparisons](docs/SPEECH_COMPARISON.md) · [Audio sources and terms](docs/assets/AUDIO_SOURCES.md)

<details>
<summary>Direct WAV links and offline playback</summary>

[Download the v0.4.0 offline player with the previous 151 clips](https://github.com/mohitkale/voiceforge/releases/download/v0.4.0/VoiceForge-Listen.html) and open it in a browser.

For all 231 recordings offline, keep [index.html](docs/listen/index.html) beside its [audio folder](docs/listen/audio).
If you [download only the player](https://github.com/mohitkale/voiceforge/raw/refs/heads/main/docs/listen/index.html),
select **Use GitHub audio** to stream individual files. The links below open or download WAVs.

| Listen for | Engine · Colab hardware | Take A | Take B |
|---|---|---|---|
| Telugu · last ball | Svara · T4 | [▶ Female](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/radio-te-f.wav) | [▶ Male](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/radio-te-m.wav) |
| Hindi · bicycle question | VoxCPM2 · T4 | [▶ Surprised](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/stage-surprise.wav) | [▶ Clear question](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/stage-clear.wav) |
| Hinglish · The family video | VoxCPM2 · T4 | [▶ Standard](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/talk-mix-hi-directed.wav) | [▶ Tighter](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/quick-mix-hi-directed.wav) |
| English · The old camera | VoxCPM2 · T4 | [▶ Female](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/note-en-enf-directed.wav) | [▶ Male](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/note-en-enm-directed.wav) |
| Hindi · The Shimla trip | VoxCPM2 · T4 | [▶ Female](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/note-hi-hif-directed.wav) | [▶ Male](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/note-hi-him-directed.wav) |
| Hinglish · The Goa photos | VoxCPM2 · T4 | [▶ Female](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/note-mix-mixf-directed.wav) | [▶ Male](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/note-mix-mixm-directed.wav) |
| Hindi · pause before चलो | VoxCPM2 · T4 | [▶ Original](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/va-joy.wav) | [▶ Shorter pause](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/va-joy-paced.wav) |
| English · “We won” | VoxCPM2 · T4 | [▶ Neutral](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/va-won-paced.wav) | [▶ Excited](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/va-won-bold-paced.wav) |
| Hindi · अच्छा, तो आप कल सुबह आ रहे हैं? | Svara · T4 | [▶ Neutral](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/svara-hi-m.wav) | [▶ Surprise](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/svara-hi-surprise.wav) |
| Hindi · changing one word | Svara · T4 | [▶ जश्न](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/svara-hi-clear.wav) | [▶ खुशी](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/svara-hi-easy-clear.wav) |
| Indian English · “We won.” | Svara · T4 | [▶ Neutral](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/svara-in.wav) | [▶ Happy](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/svara-in-happy.wav) |
| English · “park” and “afternoon” | Kokoro · CPU | [▶ US · Heart](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/kokoro-af-heart.wav) | [▶ UK · Emma](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/kokoro-bf-emma.wav) |
| Hindi · two preset speakers | Kokoro · CPU | [▶ Alpha](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/kokoro-hf-alpha.wav) | [▶ Omega](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/kokoro-hm-omega.wav) |
| Does the price sound like $12.50? | Qwen3-TTS 1.7B · T4 | [▶ Original](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/q17-raw.wav) | [▶ Spelled out](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/q17-spoken.wav) |
| Price and quantity | OpenVoice V2 · CPU | [▶ Original](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/openvoice-raw.wav) | [▶ Spelled out](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/openvoice-spoken.wav) |
| “She read the red book” | Kokoro · CPU | [▶ Original](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/kokoro-past.wav) | [▶ With hint](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/kokoro-past-hint.wav) |
| Matching the reference transcript | F5-TTS · T4 | [▶ Before fix](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/f5-spoken-legacy.wav) | [▶ Aligned](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/f5-spoken.wav) |
| “Dr. Lee” | Piper · CPU | [▶ Original](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/piper-raw.wav) | [▶ Spelled out](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/piper-spoken.wav) |

[Bhojpuri greeting](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/svara-bhojpuri.wav)

</details>

> **Project status: Early public release**
>
> The local Studio, API, engine registry, Docker setup, and supported cloning
> workflows are available. Engine installation, quality, and hardware
> requirements vary, and some integrations still need broader hardware testing.
> Milestone history lives in [ROADMAP.md](ROADMAP.md).

**VoiceForge application code is MIT licensed. Each speech engine and model has
its own terms** — see [NOTICE.md](NOTICE.md) and
[docs/ENGINE_LICENSING.md](docs/ENGINE_LICENSING.md).

## Studio

[![VoiceForge Studio with the synthetic reference, OpenVoice V2 selected and a completed three-second WAV](docs/assets/voiceforge-studio.png)](docs/DEMO_CAPTURE.md)

[First clone guide](docs/FIRST_CLONE.md) ·
[Engine matrix](docs/ENGINES.md) ·
[Demo capture](docs/DEMO_CAPTURE.md)

### Try a voice in Google Colab

[English and Hindi voice lab](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/voice_lab.ipynb) ·
[Reproduce the CPU and T4 comparison](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/compare_speech.ipynb) ·
[Results, methods and caveats](docs/SPEECH_COMPARISON.md)

Try American and British English or Hindi on a hosted CPU with Kokoro.
For Indian English and Hindi style controls, select a T4 and try Svara.
The lab uses preset voices. The separate cloning comparison uses a
synthetic reference and includes OpenVoice, F5 and both Qwen3-TTS Base sizes.

Qwen3-TTS 1.7B had the lowest mean word error among the T4 cloning trials
at **6.7% over five English prompts**. Matching F5’s transcript to the audio
it retained reduced its mean from **32.5% to 21.7%**. These small tests
measure transcript accuracy. Naturalness and regional accents need listening.

[![Word errors on one price sentence before and after expansion across seven model and device combinations](docs/assets/price-prompt.svg)](docs/SPEECH_COMPARISON.md)

### OpenVoice V2 on a hosted CPU

We used the [synthetic English reference](scripts/fixtures/f5_reference_en.wav)
to create a voice in Google Colab. VoiceForge took **40.39 seconds** to upload,
process and preview the voice with model files already on disk. A separate
Studio run verified file selection, consent, cloning, synthesis and playback.

[![Six OpenVoice requests on a two-thread CPU. Median repeat time was 7.33 seconds for 3.37 seconds of audio.](docs/assets/colab-openvoice.svg)](docs/OPENVOICE_BENCHMARK.md)

The five repeat requests took a median **2.13 seconds per second of audio**.
None of the six WAVs clipped. Whisper base.en reported **37.5% mean word error**
on one eight-word sentence. This is a narrow pronunciation check. Other engines,
languages and GPU speeds need separate measurements.

[Timings and transcripts for all six takes](docs/OPENVOICE_BENCHMARK.md) ·
[Raw measurements](docs/benchmarks/colab-openvoice.json) ·
[Studio walkthrough](docs/DEMO_CAPTURE.md) ·
[Run the same test on a GPU](docs/OPENVOICE_BENCHMARK.md#repeat-on-a-gpu)

### Multi-engine overview

One Studio/API, many local engines. This is **not** a quality ranking — engines
differ by licence, hardware, and verification status
([docs/ENGINES.md](docs/ENGINES.md)).

```mermaid
flowchart LR
  subgraph Clients
    A[Studio / curl / Reel Studio]
  end

  subgraph VoiceForge
    B[FastAPI + CloneEngine registry]
  end

  subgraph Engines
    C1[openvoice-v2<br/>CPU starter]
    C2[f5-tts / xtts-v2<br/>chatterbox / qwen3-tts]
    C3[rvc / fish-speech<br/>cosyvoice-3 / indextts-2]
  end

  A -->|HTTP + SSE| B
  B --> C1
  B --> C2
  B --> C3
```

## How it works

1. **Choose an engine** (`openvoice-v2` recommended on CPU).
2. **Upload or record** a short reference clip.
3. **Confirm consent** (Studio checkbox / API `consent=true`).
4. **Clone** — VoiceForge builds a reusable voice artifact.
5. **Synthesize** text → WAV on your infrastructure.
6. **Delete** the voice anytime (`DELETE /v1/voices/{id}` removes samples + artifacts).

```mermaid
flowchart TD
  U[Upload or record sample] --> P[Validate + preprocess]
  P --> C{consent=true?}
  C -->|no| X[Reject 422]
  C -->|yes| V[create_voice on selected engine]
  V --> R[Voice ready · SSE progress]
  R --> S[POST /v1/synthesize]
  S --> W[Optional watermark]
  W --> O[audio/wav bytes]
  R --> D[DELETE voice · wipe samples + artifacts]
```

SVG copies (open as files if you prefer): [clone flow](docs/clone-flow.svg) ·
[engine comparison](docs/assets/engine-comparison.svg)

## Responsible use

Clone **only** your own voice or a voice for which you have clear permission.

VoiceForge requires an explicit consent acknowledgement when creating a voice,
but software **cannot** independently verify ownership or legal authority.
Operators are responsible for obtaining and retaining valid permission.

Do **not** use VoiceForge for impersonation, fraud, harassment, bypassing
identity verification, or misleading people about the origin of audio.

Optional watermarking is a weak fingerprint — not tamper-proof detection.
Details: [RESPONSIBLE_USE.md](RESPONSIBLE_USE.md) ·
[docs/CONSENT.md](docs/CONSENT.md) ·
[docs/WATERMARKING.md](docs/WATERMARKING.md).

## Quick start

```bash
cp .env.example .env
# Optional: set VOICEFORGE_API_TOKEN if you will expose beyond localhost.

make start-cpu
# equivalent:
# docker compose -f docker/docker-compose.yml --profile cpu up --build
```

| URL | What |
|-----|------|
| **http://localhost:8089/** | **Studio** — engine picker, upload/record, consent, clone, synth |
| http://localhost:8089/docs | OpenAPI |
| http://localhost:8089/healthz | Liveness |

After the first build, `make start-cpu` (or compose `up` without `--build`) is
enough. Helpers: `make stop`, `make logs`, `make smoke-openvoice`.

Compose caps the CPU service at **4 CPUs / 6 GB RAM** by default. Data → `./data`;
weights → `models-cache` Docker volume. The host port is published on
`127.0.0.1` only.

**First clone:** follow **[docs/FIRST_CLONE.md](docs/FIRST_CLONE.md)**
(sample length, quiet room, expected download time, deletion).

```bash
# Optional model pre-download:
docker compose -f docker/docker-compose.yml --profile cpu run --rm voiceforge-download

# GPU (NVIDIA Container Toolkit — not typical on Mac):
# make start-gpu
```

### CPU vs GPU

| | CPU | GPU |
|---|-----|-----|
| Best for | Laptops, cheap VPS, first clone (`openvoice-v2`) | Heavier engines, RVC, faster synth |
| Verified here | CPU e2e for openvoice-v2, xtts-v2, f5-tts | Image exists; **real-GPU verification still needed** |

## Studio usage

1. Open http://localhost:8089/
2. Paste `VOICEFORGE_API_TOKEN` only if the API requires it (localhost can be open)
3. Select **openvoice-v2**, upload/record, check **consent**, clone
4. Optionally expand **Pronunciation hints** and enter a phrase per line, such as `Dr. Lee = Doctor Lee`
5. Synthesize and play, then delete voices you no longer need

[See the pronunciation controls and request format](docs/SPEECH_COMPARISON.md#pronunciation-hints-in-studio-and-the-api)

## API usage

When `VOICEFORGE_API_TOKEN` is set, send `Authorization: Bearer <token>` on `/v1/*`.

```bash
curl -s -X POST http://localhost:8089/v1/voices \
  -F "name=Demo Clone" \
  -F "engine_id=openvoice-v2" \
  -F "tier=instant" \
  -F "consent=true" \
  -F "language=en" \
  -F "files=@sample.wav"

curl -s -X POST http://localhost:8089/v1/synthesize \
  -H "Content-Type: application/json" \
  -d '{"voiceId":"<id>","text":"Hello from VoiceForge."}' \
  -o out.wav
```

```
GET  /healthz
GET  /v1/engines
POST /v1/voices          # consent=true required
GET  /v1/voices/{id}/events   # SSE progress
DELETE /v1/voices/{id}   # deletes samples + artifacts
POST /v1/synthesize      # → audio/wav
GET  /v1/metrics
```

Interactive docs: `/docs`. Configuration: `.env.example` (`VOICEFORGE_*`).

## Reel Studio integration

[Reel Studio](https://github.com/mohitkale/reel-studio) turns scripts into animated
videos and podcasts locally. It requests speech from VoiceForge over HTTP.

```mermaid
flowchart LR
  RS[Reel Studio<br/>scripts · scenes · video] -->|HTTP| VF[VoiceForge API]
  VF --> E[Selected local engine]
  E --> WAV[WAV audio]
```

See **[docs/REEL_STUDIO.md](docs/REEL_STUDIO.md)**. VoiceForge remains usable with
curl, Studio, and other apps without Reel Studio.

## Security and self-hosting

- Bearer auth when token configured; CORS allowlist; upload sniffing; path-safe
  storage; job concurrency caps; non-root Docker; pinned deps
- Full guide: **[docs/SELF_HOSTING.md](docs/SELF_HOSTING.md)**
- Report vulnerabilities privately: **[SECURITY.md](SECURITY.md)**

## Watermarking

Optional (`VOICEFORGE_WATERMARK_ENABLED`, default **false**): mixes a quiet,
voice-id-seeded noise fingerprint into synth WAVs. Not forensic proof; not a
substitute for consent. **[docs/WATERMARKING.md](docs/WATERMARKING.md)**

## Architecture

Single FastAPI process, SQLite metadata, `data/` for samples/artifacts. Optional
engines run in isolated workers or a Fish Speech sidecar when dependency pins
conflict.

```mermaid
flowchart TB
  subgraph Clients
    CLI[Studio / curl / custom apps]
  end

  subgraph Service["VoiceForge process"]
    API[FastAPI<br/>voices · synth · engines · SSE · metrics]
    REG[Engine registry]
    JOBS[Background jobs]
    API --> REG
    API --> JOBS
  end

  subgraph Storage
    DB[(SQLite)]
    DISK[data/voices · samples · artifacts]
  end

  subgraph EngineLayer["Engines"]
    INPROC[In-process<br/>openvoice · f5 · xtts · qwen3]
    WORKER[Isolated workers<br/>rvc · chatterbox · cosyvoice · indextts]
    SIDE[Fish Speech sidecar]
  end

  CLI -->|REST + SSE| API
  API --> DB
  API --> DISK
  REG --> INPROC
  REG --> WORKER
  REG --> SIDE
```

SVG: [docs/architecture.svg](docs/architecture.svg) · [docs/clone-flow.svg](docs/clone-flow.svg)

### `CloneEngine` interface

```python
class CloneEngine(Protocol):
    id: str
    label: str
    capabilities: CloneCapabilities

    def is_ready(self) -> bool: ...
    async def create_voice(self, voice_id, sample_paths, tier, language, on_progress=None) -> VoiceArtifact: ...
    async def synthesize(self, voice_id, artifact, text, opts) -> bytes: ...
```

Adding an engine = one file in `app/engines/` + one entry in
`app/engines/registry.py`.

## Roadmap

See **[ROADMAP.md](ROADMAP.md)** (completed M0–M8 + next ideas).

## Contributing

See **[CONTRIBUTING.md](CONTRIBUTING.md)** and **[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)**.
Issue/PR templates live under `.github/`.

## Licensing

- **Application code:** MIT (`LICENSE`)
- **Engines / weights:** vary — **[NOTICE.md](NOTICE.md)**,
  **[docs/ENGINE_LICENSING.md](docs/ENGINE_LICENSING.md)**
- XTTS-v2 weights are **CPML non-commercial / research**; set `COQUI_TOS_AGREED=1`
  for non-interactive download only after you accept those terms

## Documentation index

| Doc | Topic |
|-----|-------|
| [FIRST_CLONE.md](docs/FIRST_CLONE.md) | First successful clone |
| [ENGINES.md](docs/ENGINES.md) | Support matrix |
| [ENGINE_LICENSING.md](docs/ENGINE_LICENSING.md) | Licence matrix |
| [EXPERIMENTAL_STUDIO.md](docs/EXPERIMENTAL_STUDIO.md) | Mac, Docker CPU, Colab/Kaggle profiles and roadmap |
| [SPEECH_COMPARISON.md](docs/SPEECH_COMPARISON.md) | CPU and T4 tests, English and Hindi voices, pronunciation hints |
| [OPENVOICE_BENCHMARK.md](docs/OPENVOICE_BENCHMARK.md) | Colab CPU results and GPU comparison steps |
| [BENCHMARKING.md](docs/BENCHMARKING.md) | English/Hindi/Hinglish benchmark harness |
| [RESPONSIBLE_USE.md](RESPONSIBLE_USE.md) / [CONSENT.md](docs/CONSENT.md) | Safety & consent |
| [WATERMARKING.md](docs/WATERMARKING.md) | Fingerprint limitations |
| [SELF_HOSTING.md](docs/SELF_HOSTING.md) | Deploy securely |
| [REEL_STUDIO.md](docs/REEL_STUDIO.md) | Client integration |
| [DEMO_CAPTURE.md](docs/DEMO_CAPTURE.md) | Screenshots & audio |
| [GITHUB_METADATA.md](docs/GITHUB_METADATA.md) | Topics / social preview |
| [deploy-modal.md](docs/deploy-modal.md) / [Lightning](docs/deploy-lightning.md) / [Kaggle](docs/deploy-kaggle.md) | GPU cloud |
| [local-python-setup.md](docs/local-python-setup.md) | Host Python / Modal CLI |

## Development

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
ruff check app tests scripts
pip-audit
docker compose -f docker/docker-compose.yml config
```

Unit tests use a `FakeEngine` (no multi-GB downloads). Optional ML extras are
in `requirements-*.txt` / `pyproject.toml` optional deps. `GET /v1/providers`
returns model revisions, license gates, runtime support, and integration state
without importing an ML SDK or contacting a model hub.

## Repo layout

```
voiceforge/
├── app/           # FastAPI, engines, Studio static UI
├── docs/          # Guides + assets
├── docker/        # CPU/GPU images + compose
├── scripts/       # download, workers, e2e smoke
├── tests/
├── data/          # gitignored runtime data
└── models/        # gitignored checkpoints
```
