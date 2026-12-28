# Comparing speech in Google Colab

**[New bilingual comparison](BILINGUAL_CLONING.md)** · [Chatterbox V3 vs VoxCPM2](https://mohitkale.github.io/voiceforge/#compare-voices) · [New measurements](benchmarks/colab-bilingual.json)

This page covers the earlier Qwen3-TTS, F5, OpenVoice and preset runs. The bilingual follow-up reuses the English test sentences and adds matched Hindi cloning and style controls.

[Try the English and Hindi voice lab](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/voice_lab.ipynb) · [Repeat the cloning benchmark](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/compare_speech.ipynb) · [Measurements and transcripts](benchmarks/colab-speech.json)

Among the earlier **English cloning** runs below, Qwen3-TTS 1.7B had the lowest word error on a T4. The 0.6B model had a slightly higher median speaker cosine. For **expressive Indian English and Hindi**, use Svara in the voice lab. Kokoro has eight selected CPU presets. Svara, Kokoro and Piper are notebook experiments outside the VoiceForge cloning API.

## What changed

- Expand critical numbers before synthesis. In the raw prompt, the OpenVoice base tokenizer explicitly discarded digits and the transcript lost both the price and quantity. On T4, Whisper heard “$12.56” from Qwen 1.7B. All seven runs returned the intended text after expansion and normalization.
- Keep the text and audio of long references aligned. F5 1.1.20 kept **10.97 seconds** of our original 15.264-second sample. Whisper counted three retained repetitions, while the previous adapter transcribed four. The new adapter transcribes the processed audio for references longer than 12 seconds. Recreate older F5 voices to refresh cached text.
- Test sounds as well as spellings. “She read the red book before she went to bed” produced the correct written words on both Kokoro and Qwen 0.6B CPU. A [phoneme recognizer](https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft) heard /riːd/ for the first verb. Giving the phrase `She read` the spoken form `She red` changed both traces to /rɛd/. Keep this hint scoped to past-tense sentences. The T4 Qwen takes already had the intended vowel.

[![Before and after spelling out the title, amount and count](assets/price-prompt.svg)](benchmarks/colab-speech.json)

### Pronunciation hints in Studio and the API

Open **Pronunciation hints** under the synthesis text. Enter one literal phrase per line. Clear the field to disable hints. They apply to each request while the field is filled.

```text
Dr. Lee = Doctor Lee
$12.50 = twelve dollars and fifty cents
3 = three
```

<details>
<summary>See the completed Studio request</summary>

![Real Studio request with three pronunciation hints and completed WAV playback](assets/pronunciation.png)

</details>

Send the same mapping to `POST /v1/synthesize` with a ready voice.

```json
{
  "voiceId": "<ready voice id>",
  "text": "Dr. Lee paid $12.50 for 3 blue pens.",
  "pronunciations": {
    "Dr. Lee": "Doctor Lee",
    "$12.50": "twelve dollars and fifty cents",
    "3": "three"
  }
}
```

The map is optional and request-scoped. It accepts up to 32 case-sensitive phrases of 1–100 characters with spoken forms of 1–200 characters. Longer phrases win. Replacement runs once and preserves word boundaries, combining marks and decimal components. The original and expanded texts must each fit the server limit. For Hindi, try `डॉ. = डॉक्टर` with a Hindi-capable engine. Hints supply ordinary text, so results depend on the voice.

## English results

Each row covers the same **five prompts**, one take each. WER is the mean normalized word error rate across prompts, with each prompt weighted equally. RTF measures the render time per second of output. A value below 1 means faster than real time. The similarity score is the cosine between Resemblyzer embeddings of the output and the original synthetic fixture. The preset voices have no target speaker.

### Tesla T4 · 15 GiB VRAM

| Voice | Mean WER ↓ | Price WER before → after | Median render | Median RTF ↓ | Median similarity ↑ |
|---|---:|---:|---:|---:|---:|
| Qwen3-TTS 1.7B | 6.7% | 33.3% → 0.0% | 11.48 s | 3.14 | 0.860 |
| Qwen3-TTS 0.6B | 9.2% | 33.3% → 0.0% | 12.04 s | 2.73 | 0.874 |
| F5-TTS v1 | 21.7% | 83.3% → 0.0% | 4.11 s | 1.22 | 0.829 |

F5 with the extra transcript sentence averaged **32.5% WER**. Supplying the retained three sentences brought it to **21.7%**. Its raw price prompt was still difficult. The expanded price improved from 33.3% to 0% after alignment. This paired test used known transcripts and the same seed. The new adapter's processed ASR input matched the installed SDK output byte for byte.

### Hosted CPU · two virtual cores

| Voice | Mean WER ↓ | Price WER before → after | Median render | Median RTF ↓ | Median similarity ↑ |
|---|---:|---:|---:|---:|---:|
| Kokoro · Heart | 0.0% | 0.0% → 0.0% | 4.99 s | 1.71 | — |
| Piper · LJSpeech | 4.2% | 8.3% → 0.0% | 0.55 s | 0.15 | — |
| Qwen3-TTS 0.6B | 14.2% | 33.3% → 0.0% | 123.28 s | 28.76 | 0.863 |
| OpenVoice V2 | 20.8% | 66.7% → 0.0% | 7.06 s | 1.96 | 0.733 |

Do not infer a hardware speedup from these medians. Jobs shared a hosted environment, some setup and verification overlapped, and the models use different precision and caching strategies. The [six-request Studio and HTTP baseline](OPENVOICE_BENCHMARK.md) measures a separate path.

## English, Hindi and delivery

Run the [listening lab](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/voice_lab.ipynb) on a hosted runtime. Use the form controls to synthesize a line. For a batch comparison, enable the optional last cell after installing the chosen engine. Expect a large model download for the Svara route. No Drive mount or personal recordings are necessary.

| Goal | Starting point | What the check established |
|---|---|---|
| American or British English | [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md) · Heart, Michael, Emma, George | Whisper small preserved the words across all eight readings. Punctuation and speed changed together. |
| Indian English | [Svara](https://huggingface.co/kenpath/svara-tts-v1) · neutral, happy, surprise | All four takes preserved the words. The male question rose from 147 to 182 Hz in median voiced pitch with surprise. |
| Hindi with style control | Svara · start with clear | Try “हम जीत गए। चलो, आज खुशी मनाते हैं।” Whisper large-v3-turbo recovered the intended words on this take. Whisper small still made errors. |
| Hindi on CPU | Kokoro · Alpha, Beta, Omega, Psi | All four voices spoke Devanagari. Whisper small repeatedly struggled with “जश्न”. Listen before choosing one. |
| Other regional speech | Svara · polite and conversational Hindi, plus a separate Bhojpuri prompt | Different wording and voice IDs do not validate a regional accent. The Bhojpuri take is for listening only. |

Across the Svara pairs, the same sentence, speaker setting and seed were used with and without a style tag. The observed Hindi happy take went from 195 to 238 Hz in median pitch and from 3.67 to 4.01 seconds. Pitch trackers can make octave errors. A pitch change alone cannot establish emotion or preserved identity. We also tried replacing “जश्न” with “खुशी” and varying the style separately. The recognizers disagreed on several words. Reserve dialect, intelligibility and naturalness judgments for bilingual listeners. No named Hindi dialect has been verified.

## How to repeat the measurements

1. Open the [comparison notebook](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/compare_speech.ipynb). A CPU runtime selects Piper, Kokoro, Qwen 0.6B and OpenVoice. A T4 selects F5 and both Qwen sizes. Use a fresh runtime for each hardware profile. The [source snapshot](https://github.com/mohitkale/voiceforge/commit/8d7f4d0bc2ce979e30dfe2626b880d88ef35ebfd) pins the original comparison code. The notebook supplies the F5 transcript pair directly.
2. Keep the bundled [synthetic English reference](../scripts/fixtures/f5_reference_en.wav), prompts and engine settings identical. The fixed inputs are the birch sentence, a delivery instruction, a past-tense sentence and two forms of the same price. Include the 7.5-second reference only as a separate birch check. On T4 it raised Qwen 1.7B WER from 0% to 12.5% and Qwen 0.6B from 12.5% to 37.5%.
3. Save output and metadata before leaving Colab. Every measured WAV has a SHA-256 digest. The public [JSON](benchmarks/colab-speech.json) contains 47 English renders including controls, 28 bilingual and regional presets and four Hindi follow-ups. The [listening gallery](https://mohitkale.github.io/voiceforge/) includes 36 original WAVs from this run plus the bilingual follow-up. [Browse the samples and playback instructions](../README.md#listen-to-the-voices).
4. On a future rented GPU, stage the same model revisions and prompts first. Run warmups separately, record the GPU and dtype, then use several seeds and isolated repeats. Compare raw and expanded pairs and check price, quantity, names, vowel quality and the last word blind. Use the [HTTP procedure](OPENVOICE_BENCHMARK.md#repeat-on-a-gpu) for service latency. Release the rented instance before offline scoring.

### Method and limits

- These were separate Python 3.12 environments. OpenVoice used the VoiceForge adapter with Coqui 0.27.5 and YourTTS. F5 and Qwen called the model SDKs directly with known text. Qwen reused a prepared prompt. F5 used 32 steps with Vocos. Timers cover the generation call through WAV writing, including per-call processing. Setup, downloads, initial voice preparation and independent ASR are excluded.
- [Qwen3-TTS Base 0.6B](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base) produced invalid sampling probabilities in FP16 on the T4. The complete retry used FP32. [1.7B](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base) completed in FP16. The CPU F5 attempt was stopped after 371 seconds with no finished clip. The published F5 rows are T4 only.
- CPU presets used [Piper](https://github.com/OHF-Voice/piper1-gpl) 1.9.2 with en_US-ljspeech-medium and Kokoro ONNX 0.7.0 with v1.0 files. The Svara v1 examples used the [official checkpoint](https://huggingface.co/kenpath/svara-tts-v1) with SNAC at 24 kHz on T4. Check the [engine and weight terms](ENGINE_LICENSING.md) and each model card before reuse, particularly the [F5 pretrained weights](https://huggingface.co/SWivid/F5-TTS).
- English scoring used Whisper base.en, CPU, temperature zero. Raw WER and transcripts are retained. Normalization expands Dr or Dr. before Lee, the exact amount $12.50 and standalone 3, 12 and 50. A wrong price remains an error. Short clips can produce transcription errors. Preset delivery checks used Whisper small, plus large-v3-turbo for Hindi Svara clips. Pitch uses pYIN over voiced frames at 65–450 Hz.
- Python, NumPy and Torch seeds were set to 42 for the matched tests where supported. ONNX sampling can vary. One synthetic speaker, short prompts, manual transcript controls and automatic scoring limit generalization. No subjective listening scores were collected.
