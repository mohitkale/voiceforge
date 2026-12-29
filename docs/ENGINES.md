# Engine support matrix

The [registry](../app/engines/registry.py) has nine cloning adapters and one
trained voice converter (RVC). Check `GET /v1/engines` for capabilities,
configuration and cached readiness on your server. A registered adapter can
still require weights, a separate worker or GPU verification.

[Chatterbox V3 vs VoxCPM2](https://mohitkale.github.io/voiceforge/#compare-voices) · [Bilingual test results](BILINGUAL_CLONING.md)

**[Listen to the Colab samples](https://mohitkale.github.io/voiceforge/)** ·
[Qwen3-TTS 1.7B](https://mohitkale.github.io/voiceforge/#qwen3-tts-1-7b) ·
[Qwen3-TTS 0.6B](https://mohitkale.github.io/voiceforge/#qwen3-tts-0-6b) ·
[OpenVoice V2](https://mohitkale.github.io/voiceforge/#openvoice-v2) ·
[F5-TTS](https://mohitkale.github.io/voiceforge/#f5-tts)

The player also includes three preset models tested separately in the
[voice lab](../notebooks/voice_lab.ipynb) — [Svara](https://mohitkale.github.io/voiceforge/#svara),
[Kokoro](https://mohitkale.github.io/voiceforge/#kokoro) and [Piper](https://mohitkale.github.io/voiceforge/#piper).
These presets and the [Turbo](https://mohitkale.github.io/voiceforge/#chatterbox-turbo) and [OmniVoice](https://mohitkale.github.io/voiceforge/#omnivoice) cloning experiments have no VoiceForge engine IDs. See the [comparison](SPEECH_COMPARISON.md)
for the exact models and hardware used in the notebook runs.

> Application code is MIT. Each engine/model has its own terms — see
> [ENGINE_LICENSING.md](ENGINE_LICENSING.md) and root [NOTICE.md](../NOTICE.md).

## Categories

### Easiest starting point

| Engine | Why |
|--------|-----|
| **`openvoice-v2`** | Lightest zero-shot path on CPU; included in default CPU image; CPU e2e verified |

### Higher-quality / heavier zero-shot

| Engine | Notes |
|--------|-------|
| `f5-tts` | CPU e2e verified; needs clear speech (ASR for ref text); GPU preferred for speed |
| `xtts-v2` | CPU e2e verified; **CPML — non-commercial/research**; GPU preferred |
| `chatterbox` | Multilingual V3 worker; Hindi supported; pinned local weights required |
| `qwen3-tts` | In-process; ~6GB+ VRAM recommended; smoke documented |
| `voxcpm2` | Experimental opt-in worker; Hindi/English cloning; ~8GB VRAM class |

### Advanced / externally managed

| Engine | Notes |
|--------|-------|
| `rvc` | Trained conversion; **GPU required**; isolated worker; not CPU-e2e verified |
| `fish-speech` | Self-hosted HTTP sidecar; operator supplies a digest-pinned image |
| `cosyvoice-3` | Isolated worker; GPU recommended; not in default images |
| `indextts-2` | Isolated worker; GPU recommended; verify upstream licence |

## Support matrix

Statuses used below:

- **Verified** — CPU e2e claimed in-repo via `scripts/e2e_smoke_test.py`
- **Smoke-documented** — README documents a smoke command; broader verification incomplete
- **External sidecar** — readiness depends on a separate process/URL
- **GPU verification needed** — GPU path written; not run on real NVIDIA hardware during development
- **Disabled by default** — needs extra install, env, or profile

| Engine ID | Clone type | CPU | GPU | Default CPU image | Licence note (adapter string) | Verification |
|-----------|------------|-----|-----|-------------------|-------------------------------|--------------|
| `openvoice-v2` | Zero-shot | Yes | Yes | Yes (via coqui stack) | MIT (OpenVoice V2 VC) + YourTTS base (verify Coqui model card) | Verified (CPU e2e) |
| `f5-tts` | Zero-shot | Slow | Recommended | Yes | CC-BY-NC-4.0 pretrained weights; code MIT | Verified (CPU e2e) |
| `xtts-v2` | Zero-shot | Slow | Recommended | Yes | CPML — non-commercial/research only | Verified (CPU e2e) |
| `chatterbox` | Zero-shot | Yes (worker) | Optional | Worker venv; local snapshot required | MIT | [T4 worker](BILINGUAL_CLONING.md) · CPU unverified |
| `qwen3-tts` | Zero-shot | Limited | Recommended | Yes (Dockerfile installs `requirements-qwen3.txt`) | Apache-2.0 (Qwen3-TTS) | Smoke-documented |
| `voxcpm2` | Zero-shot | Experimental MPS/CPU | Recommended | No | Apache-2.0 | [T4 worker](BILINGUAL_CLONING.md) · opt-in |
| `rvc` | Trained conversion | No (requires GPU) | Required | No — GPU image | MIT (RVC model architecture — see RVC-Project) | GPU verification needed |
| `fish-speech` | Zero-shot via sidecar | Depends on sidecar | Recommended for sidecar | No | Fish Audio Research License; noncommercial/research | External pinned sidecar |
| `cosyvoice-3` | Zero-shot | Limited | Recommended (`requires_gpu=True`) | No | Apache-2.0 (Fun-CosyVoice 3.0) | GPU verification needed / extra install |
| `indextts-2` | Zero-shot | Limited | Recommended (`requires_gpu=True`) | No | Custom Bilibili IndexTTS model license | GPU verification needed / extra install |

## Per-engine detail

### `openvoice-v2`

| | |
|--|--|
| Label | OpenVoice V2 (MyShell, via Coqui VC) |
| Method | Zero-shot (YourTTS base → OpenVoice VC) |
| Reference audio | min ~3s, recommended ~8s |
| Languages (capabilities) | en, es, fr, zh, ja, ko |
| Memory category | ~2 GB VRAM class (`approx_vram_gb=2.0`) |
| Adapter readiness | `is_ready` if VC loaded or `TTS` importable |
| Known limits | Korean YourTTS lang mapped to `en` for cross-lingual VC |

### `f5-tts`

| | |
|--|--|
| Label | F5-TTS v1 (SWivid) |
| Method | Zero-shot; needs reference transcript (Whisper ASR) |
| Reference audio | min ~6s, recommended ~12s; use intelligible speech |
| Languages | en, zh (base training) |
| Memory | ~4 GB VRAM class |
| Fixture | Prefer `scripts/fixtures/f5_reference_en.wav` for automated tests |

### `xtts-v2`

| | |
|--|--|
| Label | XTTS-v2 (Coqui, community fork) |
| Method | Zero-shot |
| Reference audio | min ~6s, recommended ~20s |
| Languages | multilingual list in capabilities |
| Memory | ~4 GB VRAM class |
| Licence | **CPML non-commercial** — set `COQUI_TOS_AGREED=1` for non-interactive download |

### `chatterbox`

Use Python 3.11 in an isolated worker environment. The PyPI 0.1.7 release
supplies dependencies but predates the [V3 loader](https://github.com/resemble-ai/chatterbox/commit/3f35dfc8fbe63e5b29793289dc68f1875bb317a5).
Install the pinned loader second, keeping the released Perth watermark library.

```bash
python -m pip install -r requirements-chatterbox.txt
python -m pip install --no-deps --force-reinstall -r requirements-chatterbox-v3.txt
```

| | |
|--|--|
| Method | Zero-shot via isolated worker |
| Env | `VOICEFORGE_CHATTERBOX_PYTHON` (default `/opt/chatterbox-venv/bin/python`) |
| Model | `VOICEFORGE_CHATTERBOX_MODEL_DIR`; pinned local Multilingual V3 snapshot |
| Languages | 23 upstream multilingual languages, including English and Hindi |
| Colab comparison | [English and Hindi samples](https://mohitkale.github.io/voiceforge/#chatterbox) · V3 worker tested on Colab T4. |
| Reason for worker | numpy&lt;2 / torch pins conflict with main coqui stack |
| Limits | One `language_id` per request; native Hinglish is not claimed |

### `qwen3-tts`

| | |
|--|--|
| Method | In-process zero-shot |
| Model | `VOICEFORGE_QWEN3_TTS_MODEL_DIR`; pinned local snapshot only |
| Notes | ~6GB+ VRAM recommended in README; may fall back to x-vector-only mode without transcript |
| MPS | Correctly mapped to `mps`; upstream quality/performance remains experimental |

### `voxcpm2`

| | |
|--|--|
| Method | Experimental isolated local worker; disabled by default |
| Languages | 30 upstream languages including Hindi and English |
| Features | Reference cloning and style text; sample-free voice-design API remains roadmap |
| Retakes | Set `seed` on `POST /v1/synthesize` or use **Use next seed** in Studio. The default is 42. [Hear two delivery checks](https://mohitkale.github.io/voiceforge/#direction). |
| Config | `VOICEFORGE_VOXCPM2_PYTHON`, `VOICEFORGE_VOXCPM2_MODEL_DIR`, explicit engine allowlist |
| Colab | [English and Hindi samples](https://mohitkale.github.io/voiceforge/#voxcpm2) · pinned to `9454c2d` · [checkpoint selection and delivery controls](VOXCPM2.md) |
| Safety | Worker accepts a local directory only; no startup download |

### `rvc`

| | |
|--|--|
| Method | Fine-tune / high-fidelity conversion (`tier=high_fidelity` only) |
| Reference audio | min ~180s, recommended ~300s |
| Install | GPU image `/opt/rvc-venv`; `requirements-rvc.txt` |
| Limits | Instant tier rejected; training takes minutes |

### `fish-speech`

| | |
|--|--|
| Method | HTTP to self-hosted fish-speech server |
| Config | `VOICEFORGE_FISH_SPEECH_URL` |
| Compose | No bundled mutable image; operator must supply a digest-pinned private sidecar |
| Cloud | Does **not** use Fish Audio cloud API keys |

### `cosyvoice-3` / `indextts-2`

| | |
|--|--|
| Method | Isolated worker scripts |
| Env | `VOICEFORGE_COSYVOICE_PYTHON` / `VOICEFORGE_INDEXTTS_PYTHON` |
| Images | Not preinstalled in default CPU/GPU Dockerfiles |

## Hardware honesty

- CPU e2e was verified for **openvoice-v2**, **xtts-v2**, and **f5-tts**.
- The GPU Docker path was written carefully but **not** exercised on real NVIDIA
  hardware during development of this repository. Verify on your own GPU host.
- Do not assume equal quality or speed across engines.

`GET /v1/providers` exposes structured model pins, licence gates, platform
support, and integration status. Qwen3-ASR is an audio-intelligence provider,
not a clone engine. IndicF5 and Indic Parler-TTS are disabled manifest-only
entries and execute no remote code.
