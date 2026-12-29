# Gully Radio on a Colab T4

[Play all three sketches](https://mohitkale.github.io/voiceforge/#showcase) · [Hear nine languages](https://mohitkale.github.io/voiceforge/#match-day) · [Compare delivery](https://mohitkale.github.io/voiceforge/#direction) · [Open in Colab](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/showcase.ipynb) · [Measurements](benchmarks/colab-showcase.json)

## What to listen for

We used a single hosted Tesla T4 to generate **25 recordings** from 37 selected lines. The sketches run for 79.38 seconds together. Tap a line to hear it again, follow the English captions or copy a link to the scene. The [earlier conversations](CONVERSATIONS.md) are still in the listening room.

| Hindi sketch | Length | Listening note |
|---|---:|---|
| [The balcony catch](https://mohitkale.github.io/voiceforge/#showcase/last-ball) | 22.67 s | Listen for the switch from the catch to the argument about where Sharma ji was standing. |
| [Rasode mein kaun tha?](https://mohitkale.github.io/voiceforge/#showcase/rasode) | 15.59 s | The first word of the kitchen question was easy to lose. “अच्छा, एक बात बताओ” gives the speaker a beat before “रसोड़े”. |
| [The Goa group chat](https://mohitkale.github.io/voiceforge/#showcase/goa) | 41.12 s | Kokoro Omega stays in character across six separately generated lines. The delivery is dry, even when the group goes quiet. |

We kept a second commentary take. The first pair of voices made “छक्का” sound like “चक्का”. Two Svara Hindi references, a rewritten catch and new seeds gave the call a clearer finish in 22.67 seconds, down from 25.71. The male voice still changes tone sharply on “मैच”. Several things changed together, so we cannot isolate the effect of one setting.

We borrowed the short [kitchen question](https://indianexpress.com/article/trending/trending-in-india/kokilaben-rap-memes-spoof-video-6571117/) and wrote a new answer. The group holiday rant is original. The player links to [Kartik Aaryan’s performance on Panorama Studios](https://www.youtube.com/watch?v=HrVkN4hONcA) separately. All the speakers here are synthetic. See [sources and terms](assets/AUDIO_SOURCES.md).

## Two changes worth trying in Studio

Pick a ready VoxCPM2 voice. Hold the text, reference and seed fixed. Change only the delivery. The links below put the stronger instruction first so you can compare it with the gentler one.

| Prompt | Seed | Delivery | Length | Speaker cosine |
|---|---:|---|---:|---:|
| [Apartment · English](https://mohitkale.github.io/voiceforge/#direction/the-reveal) | 47 | Excited | 3.33 s | 0.577 |
| [Apartment · English](https://mohitkale.github.io/voiceforge/#direction/the-reveal) | 47 | Quiet delight | 3.17 s | 0.683 |
| [Bicycle · Hindi](https://mohitkale.github.io/voiceforge/#direction/the-bicycle) | 43 | Surprised | 3.02 s | 0.825 |
| [Bicycle · Hindi](https://mohitkale.github.io/voiceforge/#direction/the-bicycle) | 43 | Clear question | 2.72 s | 0.817 |

On the English line, **Quiet delight** kept the excitement without shouting. Both takes had zero word errors. On the Hindi line, **Clear question** brought back “तुम्हें”, which was barely audible in the first take. Whisper character error fell from 16.67% to 4.76% even though the speaker score went down slightly. For this line, I would keep the clearer wording.

These are two short checks. Resemblyzer cosine measures how close the voice sounds to the reference in its embedding space. It cannot tell us whether a punchline lands. Whisper large-v3-turbo transcribed each turn of the listening WAV. See the per-line text, automatic transcript and actual style string in the player.

For a retake, **Use next seed** and then synthesize again. This lets you vary the read of a single line and keep the rest. The default seed stays at 42. Listen past the last word, especially in [longer voice notes](https://mohitkale.github.io/voiceforge/#voice-notes). Choose **Brisk** to shorten long quiet stretches to 280 ms, or keep the original timing for a dramatic pause. [API example](VOXCPM2.md#using-the-controls)

## One ball, nine languages

Six to win. The ball goes up. Six! The team wins. Each pair uses the same text in its own language, with a female and a male [Svara v1](https://huggingface.co/kenpath/svara-tts-v1) preset. These are Colab examples. Svara is separate from the [Studio engines](ENGINES.md).

| Commentary | Female | Male |
|---|---:|---:|
| [తెలుగు · Telugu](https://mohitkale.github.io/voiceforge/#match-day/telugu) | 6.83 s | 6.13 s |
| [தமிழ் · Tamil](https://mohitkale.github.io/voiceforge/#match-day/tamil) | 5.03 s | 5.80 s |
| [ಕನ್ನಡ · Kannada](https://mohitkale.github.io/voiceforge/#match-day/kannada) | 6.31 s | 6.31 s |
| [मराठी · Marathi](https://mohitkale.github.io/voiceforge/#match-day/marathi) | 6.66 s | 7.77 s |
| [বাংলা · Bengali](https://mohitkale.github.io/voiceforge/#match-day/bengali) | 5.55 s | 5.12 s |
| [भोजपुरी · Bhojpuri](https://mohitkale.github.io/voiceforge/#match-day/bhojpuri) | 6.74 s | 7.94 s |
| [ગુજરાતી · Gujarati](https://mohitkale.github.io/voiceforge/#match-day/gujarati) | 6.59 s | 7.69 s |
| [മലയാളം · Malayalam](https://mohitkale.github.io/voiceforge/#match-day/malayalam) | 6.40 s | 5.63 s |
| [ਪੰਜਾਬੀ · Punjabi](https://mohitkale.github.io/voiceforge/#match-day/punjabi) | 7.08 s | 6.14 s |

The second female Kannada reading made “ಆಕಾಶಕ್ಕೆ” clearer. The Tamil retake gave the first word a cleaner start. All 18 selected calls reached the model’s end marker. Some still sound like a readout, particularly the call for six in Marathi. The Gujarati female voice runs “બોલ હવામાં” together, and the recognizer repeats a letter there. Listen to both takes before judging that phrase.

For a listening review, check the number of runs, the word for six, and the shift from suspense to celebration. The English caption gives the meaning. Whisper used a Hindi hint for Bhojpuri and can change scripts or spellings. We have no native-speaker ratings yet. To report a pronunciation issue, include the player link, the voice, the time and the word you expected.

## Repeating the run

1. Open the [notebook](../notebooks/showcase.ipynb) on a hosted T4. It checks the earlier notebook before reusing its setup and verifies the TTS weights. The [JSON report](benchmarks/colab-showcase.json) records versions, seeds, reference hashes, timings and per-turn transcripts.
2. Run the renderers sequentially. [VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) uses the retained checkpoint and synthetic references from the gallery. The scene editor works at 48 kHz and prepares mono 24 kHz PCM16 listening copies. The editor trims quiet edges and shortens internal quiet stretches of at least 370 ms to a 280 ms target. Each line gets a 5 ms fade at each end. It aims for 0.082 RMS with gain limited to 0.5–2.2, leaves 100–420 ms between lines and limits the assembled peak to 0.96. In the JSON, turn durations refer to the raw takes. Use `start` and `end` for the assembled lines. `trim_at_320_ms` records a separate estimate at the Studio default.
3. Run Svara with the happy style, seed 42 (47 for the female Kannada and Tamil takes), temperature 0.65, top-p 0.9 and repetition penalty 1.1. SNAC decodes directly at 24 kHz. The notebook checks for the end marker before including a recording. For faster starts, we removed 1.86 s and 0.76 s from the two Gujarati openings and 0.70 s from the Telugu male opening. The notebook limits each cut based on detected sound and fades in over 5 ms. The raw and edited hashes are both in the report.
4. Run the scoring cell and listen to the exported files. Compare the spoken words with the intended script even when the transcript looks correct. A new software stack or GPU can change output at the same seed.

| Selected material | Listening time | Total measured render time | Peak GPU memory allocated by PyTorch |
|---|---:|---:|---:|
| VoxCPM2 · 19 turns | 91.62 s | 250.90 s | 5,700 MiB |
| Svara · 18 calls | 115.72 s | 432.19 s | 6,633 MiB |

VoxCPM2 times cover generation. Svara times also include decoding and writing the WAV. Neither includes initial setup, model loading, discarded takes or scoring. The selected renders had no samples at or above full scale before export. The timings help plan a repeat run. The models worked on different material and the timers cover different steps.
