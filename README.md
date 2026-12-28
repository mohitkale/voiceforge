# VoiceForge

[![CI](https://github.com/mohitkale/voiceforge/actions/workflows/ci.yml/badge.svg)](https://github.com/mohitkale/voiceforge/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Clone a voice locally. Generate speech privately.**

VoiceForge is a self-hosted voice cloning studio and API: record or upload a
short sample, create a reusable voice, and synthesize speech with **multiple
local engines** — switching engines without rebuilding your workflow.

Self-hosted by design. Run it on your workstation, private server, or GPU
environment. Voice samples and generated audio go only to the infrastructure
you choose. No cloud TTS account. No per-character billing.

> **Project status: Early public release**
>
> The local Studio, API, engine registry, Docker setup, and supported cloning
> workflows are available. Engine installation, quality, and hardware
> requirements vary, and some integrations still need broader hardware testing.
> Milestone history lives in [ROADMAP.md](ROADMAP.md).

**VoiceForge application code is MIT licensed. Each speech engine and model has
its own terms** — see [NOTICE.md](NOTICE.md) and
[docs/ENGINE_LICENSING.md](docs/ENGINE_LICENSING.md).

## Listen to the voices

**[Download the HTML player](https://github.com/mohitkale/voiceforge/raw/refs/heads/main/docs/listen/index.html)** · [All 36 WAVs](docs/listen/audio) · [How we measured them](docs/SPEECH_COMPARISON.md)

Open the downloaded HTML and select **Use GitHub audio** to stream a clip on demand.
For offline listening, keep [index.html](docs/listen/index.html) beside its `audio/` folder.
Choose a sample, then **Play A then B** to hear the contrast. No VoiceForge installation is needed.

| Listen for | Engine · Colab hardware | Take A | Take B |
|---|---|---|---|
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

The links open or download short WAVs. All speech is AI-generated. The cloning
tests used a [synthetic reference](scripts/fixtures/f5_reference_en.wav).
The player also includes a [Bhojpuri greeting](https://raw.githubusercontent.com/mohitkale/voiceforge/main/docs/listen/audio/svara-bhojpuri.wav). Regional pronunciation and
emotion need listener review. See [audio sources and terms](docs/assets/AUDIO_SOURCES.md).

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

## Supported engines

### Easiest starting point

- **`openvoice-v2`** — lightest zero-shot path on CPU; CPU e2e verified

### Higher-quality / heavier zero-shot

- `f5-tts`, `xtts-v2` (CPML non-commercial), `chatterbox`, `qwen3-tts`
- `voxcpm2` (experimental, local-worker opt-in; Hindi + English)

### Advanced / externally managed

- `rvc` (GPU + training), `fish-speech` (self-hosted sidecar),
  `cosyvoice-3`, `indextts-2`

Full matrix (CPU/GPU, Docker defaults, licences, verification labels):
**[docs/ENGINES.md](docs/ENGINES.md)**.

| Engine | Clone type | CPU | GPU | Default CPU image | Licence note | Verification |
|--------|------------|-----|-----|-------------------|--------------|--------------|
| `openvoice-v2` | Zero-shot | Yes | Yes | Yes | MIT VC + [YourTTS terms](docs/ENGINE_LICENSING.md) | Verified (CPU e2e) |
| `f5-tts` | Zero-shot | Slow | Recommended | Yes | **CC-BY-NC pretrained weights** | Verified (CPU e2e) |
| `xtts-v2` | Zero-shot | Slow | Recommended | Yes | **CPML non-commercial** | Verified (CPU e2e) |
| `chatterbox` | Zero-shot | Worker/MPS | Optional | Worker only; local weights required | MIT | Multilingual V3 wiring; inference unverified |
| `qwen3-tts` | Zero-shot | Limited/MPS experimental | Recommended | Yes; local snapshot required | Apache-2.0 | Smoke-documented |
| `voxcpm2` | Zero-shot | Experimental MPS | Recommended | No | Apache-2.0 | Disabled-by-default scaffold |
| `rvc` | Trained | No | Required | No (GPU image) | MIT architecture | GPU verification needed |
| `fish-speech` | Sidecar | Depends | Recommended | External | Fish Audio Research License | Digest-pinned sidecar required |
| `cosyvoice-3` | Zero-shot | Limited | Recommended | Extra install | Apache-2.0 | GPU verification needed |
| `indextts-2` | Zero-shot | Limited | Recommended | Extra install | Custom Bilibili model license | GPU verification needed |

GPU Docker paths were written carefully but **not** run against real NVIDIA
hardware during development — please verify on your host.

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

VoiceForge stays audio-only. Reel Studio (or any client) calls HTTP:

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
