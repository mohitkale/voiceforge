# English and Hindi cloning on a Colab T4

**[Compare Chatterbox V3 and VoxCPM2](https://mohitkale.github.io/voiceforge/#compare-voices)** · [Run the notebook](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/bilingual_cloning.ipynb) · [All measurements](benchmarks/colab-bilingual.json) · [Audio sources](assets/AUDIO_SOURCES.md)

Start with **अच्छा, तो आप कल सुबह आ रहे हैं?** and choose **Play A then B**.
Listen for the final rise, the vowels in सुबह and any added words. The two
voices use the same synthetic English reference, prompt and seed. Switch
to English for the price comparison and the past-tense reading test.

## What the recordings tell us

- **For bilingual cloning, audition [VoxCPM2](https://mohitkale.github.io/voiceforge/#voxcpm2) first.** It had fewer English and Hindi transcript errors than Chatterbox V3 in this test. Its 48 kHz output took longer to synthesize. Allow time for listening before choosing a voice.
- **Spell out critical numbers.** Whisper heard the correct price and quantity from both VoxCPM2 takes. On Chatterbox V3, the expanded prompt fixed the price but the recognizer heard “brew” instead of “blue.” In [Turbo](https://mohitkale.github.io/voiceforge/#chatterbox-turbo), both the raw price take and the birch-canoe take repeated the synthetic reference. Expanding the price yielded a correct transcript. Avoid secrets in references and check the output before publishing.
- **Try guidance per line.** In [Chatterbox](https://mohitkale.github.io/voiceforge/#chatterbox), choose Hindi, then a row marked “guidance.” With guidance off, Whisper large-v3-turbo recognized सुबह in the opening question. Across six lines, its mean CER dropped from 7.5% to 6.9%, while Whisper small went from 18.9% to 20.9%. We kept the default.
- **Listen for rhythm as well as words.** In the Hindi celebration, the styled VoxCPM2 take shortens the pause before चलो. It runs 3.52 seconds versus 4.48 seconds for the standard take. The English style change on “We won” is subtler. The standard English past-tense “read” sounded like “red” across these four models, so a blanket spelling change would be unnecessary.
- **Check how each model uses the reference.** Chatterbox V3 and VoxCPM2 cloned from audio alone. For the [OmniVoice](https://mohitkale.github.io/voiceforge/#omnivoice) research run, the reference transcript supplied additional information.

## Pronunciation

Every row uses the same five English prompts from the [earlier Colab comparison](SPEECH_COMPARISON.md#english-results).
They cover the birch canoe, the delivery request, the past-tense sentence and
both forms of the price test. Each sentence gets equal weight, including both price forms.
The table shows mean word error rate (WER) and separate WERs for the two price prompts.
The last two columns are medians across these five takes. Lower real-time factor
(RTF) means faster generation. A value of 1.0 means one second of work per second of audio.

| Model | English WER ↓ | Price before → after | Render time | RTF ↓ | Speaker cosine ↑ |
|---|---:|---:|---:|---:|---:|
| [Chatterbox V3](https://mohitkale.github.io/voiceforge/#chatterbox) | 20.0% | 41.7% → 8.3% | 6.10 s | 1.72 | 0.888 |
| [VoxCPM2](https://mohitkale.github.io/voiceforge/#voxcpm2) | 2.5% | 0.0% → 0.0% | 7.69 s | 2.30 | 0.890 |
| [Chatterbox Turbo](https://mohitkale.github.io/voiceforge/#chatterbox-turbo) | 50.8% | 141.7% → 0.0% | 2.24 s | 0.63 | 0.855 |
| [OmniVoice](https://mohitkale.github.io/voiceforge/#omnivoice) | 9.2% | 33.3% → 0.0% | 3.41 s | 1.02 | 0.893 |

Whisper base.en transcribed English. We used the same title, price and number normalization
as the earlier tests. A recognizer can confuse “blue” with “brew” and can spell both
pronunciations of “read” identically. Inserted words can take WER above 100%.
The new ASR pass ran on the GPU. The earlier base.en pass ran on CPU.

The Hindi set contains the question above, both versions of the celebration,
the informal train line, the polite invitation and the meeting reminder.
The two recognizers heard each of these six standard takes independently.
Each column shows the mean character error rate (CER) against the written prompt,
including vowel marks and ignoring spaces and punctuation.

| Voice | Whisper small ↓ | Whisper large-v3-turbo ↓ | Speaker cosine ↑ |
|---|---:|---:|---:|
| [Chatterbox V3](https://mohitkale.github.io/voiceforge/#chatterbox) | 18.9% | 7.5% | 0.866 |
| [Chatterbox V3](https://mohitkale.github.io/voiceforge/#chatterbox) · CFG 0 | 20.9% | 6.9% | 0.881 |
| [VoxCPM2](https://mohitkale.github.io/voiceforge/#voxcpm2) | 15.6% | 5.1% | 0.871 |
| [OmniVoice](https://mohitkale.github.io/voiceforge/#omnivoice) | 24.6% | 9.8% | 0.847 |

Spelling variants, loanwords and ASR mistakes contribute to these numbers.
Compare within a column. Hindi CER and English WER use different units.

## Expression and speaker identity

Chatterbox increases exaggeration from 0.5 to 0.85 and reduces guidance from
0.5 to 0.3. VoxCPM2 adds either `(happy tone of voice)` or `(surprised tone of voice)`
to the input. These are different interventions. Their labels describe what
we requested. Check whether each take still says every word before judging delivery.

| Line | Chatterbox duration | VoxCPM2 duration | Chatterbox pitch | VoxCPM2 pitch |
|---|---:|---:|---:|---:|
| We won | 3.80 → 3.80 s | 4.32 → 4.32 s | 204 → 193 Hz | 194 → 200 Hz |
| The early train | 2.20 → 2.32 s | 2.40 → 2.40 s | 191 → 188 Hz | 211 → 205 Hz |
| अच्छा, तो आप… | 2.68 → 3.12 s | 2.88 → 2.88 s | 206 → 200 Hz | 193 → 207 Hz |
| हम जीत गए… | 3.48 → 3.88 s | 4.48 → 3.52 s | 202 → 218 Hz | 201 → 193 Hz |

Each cell gives the standard take followed by the styled take. Pitch is the median
of an energy-filtered YIN estimate at 16 kHz. Octave errors and unvoiced segments
can skew it. Speaker cosine uses Resemblyzer against the English reference. Cross-language
comparisons are especially sensitive to content. No human listening panel scored
naturalness, accent or emotion. One synthetic speaker and one seed cannot establish
dialect support.

## How to reproduce the run

- Open [the hosted notebook](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/bilingual_cloning.ipynb) and use a Tesla T4. The 15 GiB GPU served one model at a time. The four Python 3.11 environments are temporary. Inference uses local snapshots on the VM.
- The [15.264-second synthetic fixture](../scripts/fixtures/f5_reference_en.wav) is the only voice input. OmniVoice also received a written transcript. Individual models may trim the reference. We set the Python, NumPy and Torch seeds to 42 before each render. GPU results can vary.
- Timing includes reference conditioning in each generation call and CUDA synchronization. It excludes installation, checkpoint loading, WAV export and scoring. First-call initialization can affect the first prompt.
- The [benchmark record](benchmarks/colab-bilingual.json) gives the exact input, speaker similarity, transcripts, duration, model versions, sample counts at full scale before encoding and WAV hash. The English five-prompt summary excludes the celebration line, where straight and curly apostrophes can change tokenization. The gallery serves the original mono PCM16 files without gain adjustment or trimming. Files with samples at or beyond full scale include chat-hi.wav (2).
- Preserve the original prompts, reference hash, checkpoints and precision for any GPU comparison. Use **raw** and **spoken** as separate cases. Save the output before deleting a runtime.

## VoiceForge worker checks

We also ran the actual [Chatterbox](../scripts/chatterbox_worker.py) and
[VoxCPM2](../scripts/voxcpm2_worker.py) worker commands with the Hindi question.
These two file checks are separate from the listening set. They exercise worker loading
and generation, without starting the full API or Docker stack.

| Path | Model revision | Result |
|---|---|---|
| Chatterbox V3 | `5bb1f6ee58e5` | 2.88 s · 24 kHz |
| VoxCPM2 | `9454c2d37403` | 2.56 s · 48 kHz |

The published worker hashes are for the final files. A repeated Chatterbox worker invocation
produced a slightly different length. The CLI smoke test uses stochastic sampling.
The matched benchmark sets seeds explicitly.

The [V3 loader](https://github.com/resemble-ai/chatterbox/commit/3f35dfc8fbe63e5b29793289dc68f1875bb317a5)
accepts `t3_model="v3"`. The PyPI 0.1.7 wheel used alone lacks this parameter.
See [installation steps](ENGINES.md#chatterbox). VoxCPM 2.0.3 takes its seed
from the process RNGs. The worker now seeds them before calling the generator
and disables compilation for one-shot processes.

VoxCPM2 remains opt-in. This four-model comparison used [7936080](https://huggingface.co/openbmb/VoxCPM2/tree/7936080b41163874f38610f46f438e2c0757f9fd).
The worker smoke test used the earlier app pin [9454c2d](https://huggingface.co/openbmb/VoxCPM2/tree/9454c2d374038929bb93af51020a36474ca0457d).
The [matched revision test](VOXCPM2.md) compares both checkpoints on the same GPU and explains the current pin.

[Chatterbox Turbo](https://huggingface.co/ResembleAI/chatterbox-turbo) and
[OmniVoice](https://huggingface.co/k2-fsa/OmniVoice) are separate notebook runs.
OmniVoice uses noncommercial weights. Review [model terms](assets/AUDIO_SOURCES.md)
before reuse. Use consented or synthetic speech and keep personal details out of references.
