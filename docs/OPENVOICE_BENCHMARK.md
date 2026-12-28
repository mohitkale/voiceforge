# OpenVoice V2 on Google Colab CPU

A 15.264-second synthetic reference took **40.39 s** to turn into a ready
voice. The next six requests returned mono WAVs at 44.1 kHz.
The median of the five repeats was **7.33 s** for **3.37 s** of audio.
On this machine, generation was slower than playback.

[Raw JSON and file hashes](benchmarks/colab-openvoice.json) ·
[Measured revision](https://github.com/mohitkale/voiceforge/commit/9601cee666c8bd442d8fcd7b066d1e4f237758b2) ·
[Studio walkthrough](DEMO_CAPTURE.md)

![Request latency versus WAV length for all six requests](assets/colab-openvoice.svg)

## What ran

- **Server** — VoiceForge 0.3.1, Python 3.12.3, PyTorch and Torchaudio 2.8.0+cpu,
  coqui-tts 0.27.5, OpenVoice V2 converter and YourTTS English base.
- **Hardware** — Colab Linux x86-64, Intel Xeon at 2.20 GHz, two logical CPUs
  and two OpenMP threads. No GPU participated.
- **Input** — [synthetic English fixture](../scripts/fixtures/f5_reference_en.wav),
  24 kHz mono PCM16. Every request used “The birch canoe slid on the smooth planks.”
- **Timing** — model files were cached before starting a fresh server.
  The clone timer includes upload, preprocessing, speaker caching, a preview
  and polling every 250 ms. It excludes installation, downloads and server startup.
  The preview already exercises synthesis. “First” means first explicit request
  after ready. Each request ends when the HTTP client receives the WAV.
- **Coverage** — one clone, six sequential API requests and a separate Studio
  playback test. We kept every take. The JSON contains the model and WAV
  hashes. The browser screenshots come from separate runs.

## All six requests

| Request | Latency (s) | Audio (s) | RTF | Peak (dBFS) | WER | Similarity |
|---|---:|---:|---:|---:|---:|---:|
| First | 5.67 | 3.34 | 1.70 | -5.91 | 12.5% | 0.703 |
| Repeat 1 | 7.33 | 3.45 | 2.12 | -5.98 | 37.5% | 0.696 |
| Repeat 2 | 8.12 | 3.26 | 2.49 | -5.78 | 12.5% | 0.742 |
| Repeat 3 | 7.18 | 3.37 | 2.13 | -4.69 | 62.5% | 0.707 |
| Repeat 4 | 5.93 | 3.27 | 1.81 | -5.79 | 50.0% | 0.689 |
| Repeat 5 | 7.45 | 3.48 | 2.14 | -6.54 | 50.0% | 0.682 |

RTF is request time divided by audio duration, calculated per take.
The median repeat RTF was **2.13**. A value under 1 means generation beat
playback speed. The lowest and highest repeat times were **5.93 s** and
**8.12 s**. No sample reached the clipping threshold of 0.999 absolute amplitude.

### What the recognizer heard

Whisper base.en (openai-whisper 20250625) ran on CPU with English selected,
temperature zero and no prompt. The mean word error rate (WER) across the
six takes was **37.5%**. Each single word edit moves the result by 12.5
percentage points on this eight-word sentence.

| Request | Uncorrected transcript |
|---|---|
| First | The birch canoes slid on the smooth planks. |
| Repeat 1 | The birch can use lid on the smooth planks. |
| Repeat 2 | The birch canoes slid on the smooth planks. |
| Repeat 3 | A birch can use slit on a smooth planks. |
| Repeat 4 | The birch can use lid on a smooth planks. |
| Repeat 5 | A birch can use lid on the smooth planks. |

The repeated split around “canoe slid” deserves a listening test. Recognition
errors can originate in either synthesis or transcription. Include a longer
passage and a second reference before drawing conclusions about intelligibility.

Resemblyzer 0.1.4 compared each WAV with the original reference by cosine
similarity. The median was **0.699** across six takes. It measures the proximity of two
embeddings. It does not express a percentage of voice accuracy. A single synthetic voice cannot
establish quality across speakers, languages or models.

## Repeat on a GPU

Run these commands on the GPU host. Keep the API on loopback. Use a separate
test database and install the client dependencies outside the server environment.
The commands assume a fresh checkout of this branch, Docker Compose, the NVIDIA
Container Toolkit and uv. GPU verification is pending.

1. Record the git revision, GPU and driver. Build once and check CUDA inside the
   container. Stop if the container cannot see the selected device.

```bash
git rev-parse HEAD
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv
uv venv --python 3.12 /tmp/vf-client
uv pip install --python /tmp/vf-client/bin/python -e '.[dev]'
docker compose -f docker/docker-compose.yml --profile gpu up -d --build voiceforge-gpu
docker compose -f docker/docker-compose.yml exec -T voiceforge-gpu python -c \
  'import torch; print(torch.__version__, torch.version.cuda); assert torch.cuda.is_available(); print(torch.cuda.get_device_name(0))'
```

2. Check the server configuration for CPU overrides. Set the same API token in the
   client environment if authentication is enabled. Cache the two models with a
   disposable smoke run. Then restart the service so only the model files are warm.

```bash
curl -fsS --retry 30 --retry-connrefused --retry-delay 2 http://127.0.0.1:8089/healthz
/tmp/vf-client/bin/python scripts/e2e_smoke_test.py --engine openvoice-v2 \
  --reference-wav scripts/fixtures/f5_reference_en.wav \
  --text 'The birch canoe slid on the smooth planks.'
docker compose -f docker/docker-compose.yml restart voiceforge-gpu
```

3. Wait for a healthy response, then run the same six requests. Monitor GPU activity
   with `nvidia-smi` during synthesis. Record the device used, peak memory and any
   failures. Capture model hashes before comparing results. A successful CUDA
   probe alone cannot rule out CPU fallback.

```bash
curl -fsS --retry 30 --retry-connrefused --retry-delay 2 http://127.0.0.1:8089/healthz
GPU=$(nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader)
RUN=$(mktemp -d)/openvoice
/tmp/vf-client/bin/python scripts/benchmark_clone.py --hardware "$GPU" --output "$RUN"
printf 'Save these files before releasing the machine — %s\n' "$RUN"
```

The timed script deletes its own voice. The earlier smoke run leaves a test
voice in the disposable database. Save `report.json` and all six WAVs privately
before releasing the GPU. Stop the service with `docker compose -f docker/docker-compose.yml --profile gpu stop voiceforge-gpu` and release the paid instance through
the hosting provider. Stopping Docker alone may leave the instance billable.

### Score on a CPU

Use the same checkout, copy the private run directory to the scoring runtime
and set `RUN` to its path. This step can wait until after GPU release.
The separate environment keeps the optional audio libraries out of the server.
The Setuptools constraint supplies the legacy `pkg_resources` import in webrtcvad.

```bash
uv venv --python 3.12 /tmp/vf-score
uv pip install --python /tmp/vf-score/bin/python --torch-backend cpu \
  torch==2.8.0 'setuptools<81' -e '.[benchmark]'
MPLBACKEND=Agg OMP_NUM_THREADS=2 /tmp/vf-score/bin/python scripts/score_clone.py "$RUN"
```

The scorer verifies all six file hashes and the fixture before loading models.
It writes `scored.json`. Compare median repeat latency and RTF, word errors,
speaker similarity and clipping side by side. Keep the [multilingual benchmark](BENCHMARKING.md)
separate. For notebook subprocesses, set `MPLBACKEND=Agg` in the engine
environment as well to avoid inheriting Colab's inline Matplotlib backend.
