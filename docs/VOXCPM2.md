# VoxCPM2 on Colab and Hostinger · English and Hindi

[Listen to the two checkpoints](https://mohitkale.github.io/voiceforge/#weights) · [Hear the pauses](https://mohitkale.github.io/voiceforge/#pauses) · [Try the deliveries](https://mohitkale.github.io/voiceforge/#expression) · [Run on Colab](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/voxcpm2_revisions.ipynb)

**VoiceForge 0.4.0 keeps the earlier weights, `9454c2d`.** The checkpoints tied on English accuracy. The earlier one did better on our primary Hindi recognizer. The newer one had a small Hindi speaker-similarity advantage, and Whisper small preferred it. I heard a longer pause after “अच्छा” on the newer take and no consistent improvement across the two languages. With only six Hindi lines, this is a conservative choice for the default.

## Matched results before editing

| Metric | Earlier · 9454c2d | Newer · 7936080 |
|---|---:|---:|
| English WER · Whisper base.en | 1.79% | 1.79% |
| Hindi CER · Whisper large-v3-turbo | 2.59% | 5.12% |
| Hindi CER · Whisper small | 18.32% | 15.57% |
| English median speaker cosine | 0.884 | 0.879 |
| Hindi median speaker cosine | 0.858 | 0.871 |
| English median RTF | 2.30 | 2.32 |
| Hindi median RTF | 2.35 | 2.35 |
| Longest internal gap on the 13 scored lines | 1.08 s | 1.24 s |

Both English runs transcribed “canoe” as “canoes”. The price and quantity survived both the raw and the spelled-out prompt. On “अच्छा, तो आप कल सुबह आ रहे हैं?”, the larger Hindi recognizer returned “रहे हैं” on the earlier checkpoint and “रही हैं” on the newer one. The gap after “अच्छा” was 460 ms versus 600 ms. Listen to both before drawing conclusions about the ending.

Both model files and tokenizer configurations differ. The audio VAE, tokenizer vocabulary and model configuration matched. Fourteen neutral rerenders on the newer revision were byte-identical to existing gallery clips. The player reuses their files and keeps timing and scoring metadata for each experiment.

## GPU comparison

[Play all 40 matched pairs](https://mohitkale.github.io/voiceforge/gpu/) · [RTX 5090 results with T4 pairs](listen/gpu/results.json) · [Colab source data](benchmarks/voxcpm2-revisions.json)

The Hostinger RTX 5090 generated speech **3.35× faster** on the default
checkpoint by the ratio of median real-time factors (RTF). The two devices
sounded close on the four pairs I checked. I would use the 5090 for faster
iteration and keep evaluating pronunciation by ear.

| Unedited audio | T4 · 9454c2d | 5090 · 9454c2d | T4 · 7936080 | 5090 · 7936080 |
|---|---:|---:|---:|---:|
| Median RTF · 13 neutral lines | 2.309 | 0.689 | 2.336 | 0.698 |
| Median RTF · excluding the first call | 2.307 | 0.687 | 2.332 | 0.697 |
| English WER · base.en | 1.79% | 0.00% | 1.79% | 3.57% |
| Hindi CER · large-v3-turbo | 2.59% | 3.60% | 5.12% | 3.60% |
| Hindi CER · small | 18.32% | 14.15% | 15.57% | 13.90% |
| English median speaker cosine | 0.884 | 0.883 | 0.879 | 0.875 |
| Hindi median speaker cosine | 0.858 | 0.863 | 0.871 | 0.876 |
| Longest internal gap | 1.08 s | 1.08 s | 1.24 s | 1.08 s |
| Render time · all 20 calls, summed | 199.06 s | 72.76 s | 171.31 s | 57.06 s |
| Generated audio · all 20 calls | 70.72 s | 70.40 s | 70.40 s | 70.24 s |

**Listening notes on the default checkpoint**

* [Celebration](https://mohitkale.github.io/voiceforge/gpu/#original/joy) has the same conspicuous 1.08 s break before चलो on both cards. The [morning question](https://mohitkale.github.io/voiceforge/gpu/#original/hi) keeps a 460 ms pause after अच्छा.
* [Birch canoe](https://mohitkale.github.io/voiceforge/gpu/#original/birch) sounded similar on both. Whisper transcribed “canoes” on the T4 and “canoe” on the 5090. This one word explains the entire English score change.
* [Tea or coffee](https://mohitkale.github.io/voiceforge/gpu/#original/formal) accounts for the primary Hindi score change. The recognizer returned रखिए versus रखिये. Both clips still sound like the same invitation. Differences in spelling and recognition can move the scores even when the voice sounds similar.

**Protocol.** The 5090 repeated the [notebook](../notebooks/voxcpm2_revisions.ipynb)
render and scoring code for 20 prompts per checkpoint. We verified the reference
and checkpoint file hashes, prompt text, order, style cues, seed, generation
settings and software versions. The headline includes seven English and six
Hindi lines. Six guided clips and the pronunciation hint appear only in the
listening pairs and all-call totals. All WAVs are unedited and none clipped.

The first render on the default model took 40.43 s on the T4 and 23.68 s on
the 5090. Its timer includes any first-use work inside generation. The sum of
all 20 calls gives a **2.74×** wall-time speedup on that model. Both summaries
exclude provisioning, downloads, model loading, recognition and exporting.

The Hostinger machine had 4 CPU cores, 8 GB of system RAM, 32 GB of GPU memory
and driver 580.178.04. PyTorch 2.8.0 used CUDA 12.8 on the 5090 and 12.6 on
the T4. To fit the host memory limit, the 5090 loader constructed the model
inside `with torch.device("cuda"):` in `VoxCPM2Model.from_local`. Inference
used the original checkpoint files and settings. No output file was identical
across devices. This one run per environment cannot separate GPU, software and
host effects or establish a general difference in naturalness.

## Shorter pauses

Of 40 matched takes, **19** qualified for a timing edit. The other 21 stayed byte-for-byte unchanged. Nine edits saved 4.14 seconds on the earlier revision and ten saved 3.92 seconds on the newer one. No render reached full scale.

| Earlier checkpoint | Original | With 320 ms target | What to listen for |
|---|---:|---:|---|
| Hindi celebration | 4.32 s | 3.56 s | The gap before चलो falls from 1.08 s to 0.32 s. The 340 ms break stays. |
| English good news | 4.32 s | 4.13 s | The break after “We won” changes from 510 to 320 ms. |
| Hindi invitation | 4.96 s | 4.28 s | The gap before चाय falls from 1.00 s to 0.32 s. |
| Cheerful Hindi celebration | 4.16 s | 3.24 s | The unedited style alone left a 1.24 s pause. |

With the 320 ms policy, English WER stayed at 1.79% on both revisions. The primary Hindi CER rose from 2.59% to **3.60%** on the earlier one and stayed at 5.12% on the newer one. The change came from “रखिए” becoming “रखिये” in the invitation transcript. The spoken phrase still sounds intact. Whisper small moved in the other direction on the earlier revision, from 18.32% to 15.65%. Recognition can shift when pauses change even though the speech samples on either side are preserved.

## Delivery

The [expression player](https://mohitkale.github.io/voiceforge/#expression) holds the checkpoint and pause policy constant. The [model versions view](https://mohitkale.github.io/voiceforge/#weights) compares only raw takes. Style instructions describe the requested acting. Their strength varies by sentence.

| Studio preset | Model instruction | Example |
|---|---|---|
| Warm conversation | warm, friendly, conversational tone | “अरे यार” moves more quickly into the question. The delivery request sounds softer. |
| Cheerful | slightly faster, cheerful tone | The median pitch in “We won” rises from 196 to 207 Hz. |
| Surprised | genuinely surprised, rising intonation | Try the question about the train. The effect is subtle. |
| Excited | very excited, joyful exclamation, smiling, energetic and fast | With pacing on, the English celebration takes 3.72 s and the Hindi one takes 3.27 s. |

The last preset came from four **additional** takes on the retained checkpoint. Both excited lines matched their primary recognizers after trimming. A stronger astonished delivery matched the English train question but had 9.09% Hindi character error on the morning question. We kept both samples for inspection and left that instruction out of the presets. These four takes are separate from the checkpoint rankings. The gallery has 21 timing pairs including two from this follow-up.

## Model setup

VoxCPM2 remains [opt-in](EXPERIMENTAL_STUDIO.md). Existing installations of the earlier checkpoint can keep their files. New explicit downloads use the full SHA. On a configured host, run `python scripts/download_models.py --engine voxcpm2` from the project environment. To keep a different snapshot intact, choose a separate empty `VOICEFORGE_VOXCPM2_MODEL_DIR` before downloading and point the worker there. Starting VoiceForge does not fetch the checkpoint.

## Reproduce the run

The [notebook](../notebooks/voxcpm2_revisions.ipynb) checks for a hosted GPU and uses a temporary directory. It verifies the [reference](../scripts/fixtures/f5_reference_en.wav) and [prior prompt set](benchmarks/colab-bilingual.json) against fixed SHA-256 values. The [data file](benchmarks/voxcpm2-revisions.json) includes model file digests, package versions, prompts, peak levels, timings, transcripts and per-file hashes. We added gallery filenames and the checkpoint selection after export.

| Setting | Value |
|---|---|
| Earlier snapshot | [9454c2d](https://huggingface.co/openbmb/VoxCPM2/tree/9454c2d374038929bb93af51020a36474ca0457d) |
| Newer snapshot | [7936080](https://huggingface.co/openbmb/VoxCPM2/tree/7936080b41163874f38610f46f438e2c0757f9fd) |
| Hardware | One hosted Google Colab Tesla T4, 15,360 MiB |
| Software | VoxCPM 2.0.3, PyTorch 2.8.0, Transformers 4.57.3, BF16 model configuration |
| Input | 15.264 s of synthetic English speech, audio-only reference, seed 42 per take |
| Decoder | Guidance 2.0, 10 inference steps, maximum length 380, denoising and compilation off |
| Output | Mono 48 kHz PCM16, before API resampling or watermarking |
| Design | Earlier checkpoint first, then newer. Each ran 14 unstyled inputs and six style variants. Every shortened file was transcribed again. |

The English score is the mean of seven line-level word error rates (WER) from Whisper base.en. It includes the raw and spelled-out price and excludes the separate past-tense hint. The scoring script treats equivalent number and title spellings alike and normalizes curly apostrophes. It compares the raw price against the spelled-out line and the “red” hint against “read”. The earlier [four-model comparison](BILINGUAL_CLONING.md) used a different subset. Compare revisions **within** this run.

The Hindi score is the mean of six character error rates (CER) from Whisper large-v3-turbo. It retains letters, marks and numbers after Unicode normalization. Whisper small provides a second reading. An alternate spelling or recognition error can move the score. Neither recognizer measures accent, emotion or dialect authenticity.

Speaker cosine measures similarity to the synthetic reference with Resemblyzer. Pitch estimates use YIN on higher-energy frames and can be an octave off. Real-time factor (RTF) divides synchronized model generation time by output duration. Lower is faster. The timers exclude model loading, downloads, worker startup, speech recognition and post-processing. One voice and seed make these examples useful for auditioning. They cannot predict performance across speakers or production hardware.

## Using the controls

With a ready VoxCPM2 voice in Studio, try **Quiet delight** or **Clear question** alongside **Warm conversation**, **Cheerful**, **Excited** and **Surprised**. [Compare the new deliveries](https://mohitkale.github.io/voiceforge/#direction). Choose **Use the style field below** for your own instruction, or leave the field blank for a neutral take. Listen again with the text and delivery held constant when changing timing.

```json
{
  "voiceId": "your-ready-voxcpm2-voice",
  "text": "हम जीत गए। चलो, आज जश्न मनाते हैं।",
  "language": "hi",
  "style": "slightly faster, cheerful tone",
  "pauseLimitMs": 320,
  "seed": 42,
  "sampleRate": 48000
}
```

Send this body to `POST /v1/synthesize`. A pause target can be an integer between 200 and 1500 ms, or `null` to preserve original timing. Studio also offers 280 ms for brisk dialogue and 500 ms for relaxed delivery. Other engines keep their own timing.

The optional VoxCPM2 `seed` is an integer from 0 through 4294967295, defaulting to 42. Keep it fixed while changing style. To try another performance, click **Use next seed**, then **Synthesize**. This changes only the seed. Check the final sentence and listen past it for extra speech, as in the [Hindi retake](CONVERSATIONS.md#one-uninterrupted-generation-per-speaker). A different seed can also change pronunciation. Keep the take you prefer.

The [pause editor](../app/engines/pauses.py) measures RMS in 10 ms frames. The quiet threshold is the smaller of 0.003 and 1.5% of peak frame RMS. Only gaps bounded by speech and at least 90 ms longer than the target qualify. It keeps both edges and blends the centre over 8 ms. Leading and trailing padding, short breaths and the samples outside the edited gaps stay in place. Quiet consonants can still be hard to distinguish from silence. Use original timing for dramatic pauses. Processing precedes sample-rate conversion and any configured watermark.
