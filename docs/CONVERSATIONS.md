# How conversational does VoxCPM2 sound?

[Compare the scenes](https://mohitkale.github.io/voiceforge/#conversations) · [Hear the voice notes](https://mohitkale.github.io/voiceforge/#voice-notes) · [Replay on Colab](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/conversations.ipynb)

Start with **[The family video](https://mohitkale.github.io/voiceforge/#conversations/hinglish-timing)**.
Pick turn three and listen through the reply. In B, “कौन सा part?” comes in
sooner and still has a soft, questioning rise. This was my preferred cut.
The same timing change made little difference in English. I'd keep the standard
pause policy for general use.

## What to listen for

These are listening observations from a small, scripted test. Each numbered
button jumps to a speaker. Switching A and B replays the current line from its
own start time. **Play A then B** plays both recordings in full.

| Comparison | What I heard |
|---|---|
| [English · the bakery](https://mohitkale.github.io/voiceforge/#conversations/english-delivery) | The neutral “We got the apartment” lands almost like a question. Direction gives the reveal a real lift, but the voice gets much louder and sounds less like the man in the earlier lines. |
| [US and UK reference voices](https://mohitkale.github.io/voiceforge/#conversations/english-us-uk) | Try line five. The British reference gives “Oh, hang on” a longer vowel and an audible breath before “there’s a key in here”. The American pair moves through the reveal faster. |
| [Hindi · the bicycle](https://mohitkale.github.io/voiceforge/#conversations/hindi-cast) | My pick is B, the Kokoro pair. In A, the beginning of “तुम्हें कहाँ मिली?” almost disappears. B keeps the question clear and the last “अभी?” sounds playfully incredulous. The [neutral Svara version](https://mohitkale.github.io/voiceforge/#conversations/hindi-delivery) also preserves “तुम्हें”. |
| [Hinglish · mixed or Devanagari](https://mohitkale.github.io/voiceforge/#conversations/hinglish-spelling) | Both keep “family group” and “replay” intelligible. The respelling gets through the opening a little faster. I'd keep the mixed text and use spelling hints for specific trouble spots. |
| [Hindi](https://mohitkale.github.io/voiceforge/#conversations/hindi-regional) and [Hinglish](https://mohitkale.github.io/voiceforge/#conversations/hinglish-regional) · Delhi vs Mumbai | I hear a difference in the rhythm of “अरे, वही तो best part है!” but couldn't reliably identify a city from either take. These examples test the instructions. They need local listener review. |

### How much did the pauses change?

| Scene | Standard | Tighter | Longest quiet gap |
|---|---:|---:|---:|
| [English](https://mohitkale.github.io/voiceforge/#conversations/english-timing) | 26.70 s | 26.36 s | 360 → 300 ms |
| [Hindi](https://mohitkale.github.io/voiceforge/#conversations/hindi-timing) | 26.53 s | 25.14 s | 390 → 300 ms |
| [Hinglish](https://mohitkale.github.io/voiceforge/#conversations/hinglish-timing) | 26.52 s | 24.94 s | 710 → 460 ms |

The quiet-gap column compares the longest stretch in either edit, including
the time between speakers. Shortening it left the English transcripts unchanged.
On the Hindi scene, character edits rose from 18 to 19 out of 273. Listen to
the onsets of the replies when tuning the silence editor.

### Does the voice stay consistent?

All 90 dialogue turns scored closer to their assigned synthetic reference
than to the other voice in the scene. The median similarity to the assigned
voice was 0.832. That still leaves room for audible changes. On “We got the
apartment”, the speaker similarity fell from 0.725 in the neutral delivery
to 0.578 in the excited delivery. I'd dial back the last instruction before
using this cast for narration.

## One uninterrupted generation per speaker

| Story | Input words | Female | Male |
|---|---:|---:|---:|
| [The old camera](https://mohitkale.github.io/voiceforge/#voice-notes/english) · English | 52 | 12.29 s | 13.37 s |
| [The Shimla trip](https://mohitkale.github.io/voiceforge/#voice-notes/hindi) · Hindi | 52 | 16.58 s | 23.46 s |
| [The Goa photos](https://mohitkale.github.io/voiceforge/#voice-notes/hinglish) · Hinglish | 48 | 14.10 s | 12.78 s |
| [The Shimla trip · retake](https://mohitkale.github.io/voiceforge/#voice-notes/hindi-retry) · Hindi | 52 | 14.58 s | 14.94 s |

The English voices deliver 52 words in just over 12 and 13 seconds. Whisper
heard all of them. The female voice leaves no internal gap of 150 ms or more,
which makes the story feel hurried. The male Hinglish read also moves quickly
through “And guess what?” and the switch back to Hindi.

**Listen past the last word of the first male Hindi take.** The intended ending
“कितनी यादें छुपी होंगी उसमें” finishes at about 16 seconds. The voice carries
on with roughly seven seconds of unrelated, garbled speech. The transcript
omits it. The gallery keeps this example for diagnosis.

On the [retake](https://mohitkale.github.io/voiceforge/#voice-notes/hindi-retry),
we changed the seed from 42 to 43 for **both voices**. I heard both finish
cleanly. The male note lasts 14.94 seconds and the female note 14.58 seconds.
The character edit counts were 8 and 7 out of 187 respectively. This fixes
the example without cutting the waveform. It does not establish a universal
seed preference. For a long script, check the final sentence and the audio
after it, then regenerate any bad take before reaching for a faster GPU.

## Recognition and GPU time

| Input | Dialogue | Voice notes | Combined |
|---|---:|---:|---:|
| English word edits | 0 / 352 (0.00%) | 0 / 104 (0.00%) | 0 / 456 (0.00%) |
| Hindi character edits | 63 / 1365 (4.62%) | 17 / 374 (4.55%) | 80 / 1739 (4.60%) |

These are pooled counts on the original scripts. They include the flawed male
note and exclude the three timing edits and the second-seed follow-up. They
measure agreement with an automatic transcript. In Hindi, “साइकिल” versus
“साइकल” and omitted diacritics count as edits. Repeated lines across casts
share their text, so the denominators overstate the variety of the test.

The first recognition pass cut both Hindi transcripts short. Allowing 400
tokens on long takes recovered the final words in both, bringing the error
counts from 24 to 8 and from 19 to 9 on the same recordings. The original
six transcripts are in `initial_note_decode`. The extra speech illustrates
why this score needs a listening check. We did not compute a single error rate
for the mixed-script samples.

GPU totals include the two follow-up renders. They exclude repeated edits.

| Rendered material | Model calls | Raw speech | Generation | Time / audio |
|---|---:|---:|---:|---:|
| Dialogues, including respelling | 90 | 431.04 s | 1034.00 s | 2.40× |
| Voice notes | 8 | 145.44 s | 347.46 s | 2.39× |
| All unique renders | 98 | 576.48 s | 1381.46 s | 2.40× |

Peak PyTorch allocation during generation reached **6,268 MiB** on the 15 GiB
T4. No raw samples reached full scale. The 26 published WAVs total **9 minutes
56 seconds** including the three shorter edits. This is a generation benchmark.
It excludes the time spent loading models and running the recognizer.

## How the scenes were made

The [hosted notebook](../notebooks/conversations.ipynb) uses the pinned
[VoxCPM2 snapshot](https://huggingface.co/openbmb/VoxCPM2/tree/9454c2d374038929bb93af51020a36474ca0457d).
It uses the same audio-only reference mode as VoiceForge's instant worker.
Weights load once per batch on one Google Colab Tesla T4. All voices are synthetic.
This tests the model and timing controls. Multi-speaker scene assembly is a
notebook experiment.

| Variable | Setting |
|---|---|
| Model | VoxCPM 2.0.3, BF16 configuration, no compilation or denoiser |
| Decoder | Guidance 2.0, 10 inference steps, maximum length 380 |
| Seed | 42 plus the zero-based turn index, 43 on the two Hindi retakes. Reset for Python, NumPy and Torch |
| Reference | A single synthetic clip per voice, between 2.56 s and 4.35 s |
| Output | Generated at 48 kHz, distributed at 24 kHz mono PCM16 |
| Timing | CUDA-synchronized generation time, excluding download, loading, assembly and scoring |

The three scripts alternate a female reference on lines 1, 3 and 5 and a male
reference on lines 2, 4 and 6. Each voice note has a single reference and one
model call. A note is still subject to the same silence editor as the dialogues.

| Reference source | Female | Male |
|---|---|---|
| [Svara](https://huggingface.co/kenpath/svara-tts-v1), Indian English | [Indian English](listen/audio/svara-in.wav) | [Indian English](listen/audio/svara-in-m.wav) |
| Svara, Hindi and Hinglish | [Hindi clear](listen/audio/svara-hi-clear.wav) | [Hindi casual](listen/audio/svara-hi-casual.wav) |
| [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md), American English | [Heart](listen/audio/kokoro-af-heart.wav) | [Michael](listen/audio/kokoro-am-michael.wav) |
| Kokoro, British English | [Emma](listen/audio/kokoro-bf-emma.wav) | [George](listen/audio/kokoro-bm-george.wav) |
| Kokoro, Hindi and Hinglish | [Alpha](listen/audio/kokoro-hf-alpha.wav) | [Omega](listen/audio/kokoro-hm-omega.wav) |

The American, British and Indian English comparisons change the voices as well as
the reference accent. In the Delhi and Mumbai comparisons, only the regional
instruction changes. VoxCPM2 can ignore a prompt. The recordings need evaluation
by listeners familiar with the local varieties. The reference labels describe
the synthetic source and do not certify the generated accent or perceived gender.

## What changed between takes

- **Delivery** compares the same two voices without any style text and with a
  different acting instruction per line. The opening of the family video is
  worried, the fourth line curious and the punchline amused.
- **Spelling** changes the written form of the English words in the Hinglish
  script. For example, “family group” becomes “फ़ैमिली ग्रुप”. The cast,
  intentions and seeds stay the same.
- **Timing** reuses each raw turn. The [standard pause editor](../app/engines/pauses.py)
  targets 320 ms for internal quiet gaps at least 410 ms long. The tighter
  comparison uses 230 ms for gaps of at least 320 ms. It also reduces the five
  inter-turn silences from 210, 150, 240, 170 and 260 ms to 130, 100, 150,
  110 and 200 ms. It keeps 70 ms before audible speech when an onset has
  at least 250 ms of quiet lead-in. Real gaps can be longer than the added silence.
- **Mixing** removes quiet outer padding while retaining up to 40 ms before and
  60 ms after each detected span. It applies a 5 ms edge fade, downsamples,
  inserts the turn breaks and attenuates only if the peak exceeds 0.96. The
  timing edits never speed up the voice.

## How to read the numbers

Whisper large-v3-turbo decoded each published turn separately with temperature
zero and no previous text. For English, we divided total word edits by target
words. Hindi uses Unicode letters, marks and digits after NFKC normalization,
with character edits divided by target characters. A single spelling can move
the result. For Hinglish, we used a Hindi language hint and compared the audio
by ear because the same spoken words can appear in two scripts.

Speaker cosine is the median Resemblyzer similarity between the rendered turns
and their assigned references. Each dialogue turn also has a similarity to the other
speaker. A lower score for the assigned voice flags a line for review. It is insufficient to
prove a speaker swap. Pitch estimates use YIN on higher-energy frames. Neither
similarity, pitch nor recognition error measures how human a performance sounds.

For a later GPU comparison, use the same prompts, references, seeds, decoder
and timing. Compare synchronized generation time against the **raw** duration,
exclude repeated timing edits from totals and record model loading separately.
Save blind listener ratings for conversational timing, speaker consistency,
accent and word clarity before changing a default.

[Machine-readable measurements](benchmarks/colab-conversations.json) · [Audio sources and terms](assets/AUDIO_SOURCES.md) · [Short-prompt baseline](VOXCPM2.md)
