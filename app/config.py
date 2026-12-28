"""Application settings, loaded from environment variables / `.env`.

Mirrors Reel Studio's convention of one bearer token gating everything
beyond localhost (`MCP_API_TOKEN` there, `VOICEFORGE_API_TOKEN` here).
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

VOXCPM2_REVISION = "9454c2d374038929bb93af51020a36474ca0457d"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="VOICEFORGE_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Local-first default. Containers explicitly bind 0.0.0.0 internally but
    # Compose publishes the port on 127.0.0.1 only.
    host: str = "127.0.0.1"
    port: int = 8089

    # Bearer token required on every /v1/* request when set. Leave unset only
    # for pure localhost/dev use — the app logs a loud warning if it is.
    api_token: str | None = None

    # Comma-separated list of allowed CORS origins, e.g.
    # "http://localhost:3000,https://reel.example.com". Empty = no cross-origin
    # requests are allowed (same-origin / server-to-server / curl still work).
    cors_origins: str = ""

    data_dir: Path = Path("data")
    models_dir: Path = Path("models")

    # "cpu", "cuda", "mps", or "auto" (CUDA, then Apple MPS, then CPU).
    device: str = "auto"

    # Upload / request limits — deliberately conservative for a local-first,
    # single-user service so one bad request can't exhaust disk or CPU/GPU.
    max_upload_mb: int = 50
    max_samples_per_voice: int = 10
    max_synth_chars: int = 5000
    min_sample_seconds: float = 3.0
    max_sample_seconds: float = 600.0

    # Only one heavy ML job (training/synthesis) runs at a time by default —
    # protects CPU-only / small-GPU hosts from being overwhelmed.
    max_concurrent_jobs: int = 1

    # Trim silence / normalize reference uploads before cloning (M2).
    preprocess_samples: bool = True

    # RVC high-fidelity tier (M4) — runs in an isolated worker venv.
    # Defaults to /opt/rvc-venv/bin/python when present (GPU Docker image).
    rvc_python: Path | None = None
    rvc_epochs: int = 50
    rvc_batch_size: int = 4

    # M8 engines — optional sidecars / isolated workers.
    # Fish Speech: local open-weights HTTP API (no Fish Audio cloud keys).
    fish_speech_url: str | None = None
    # CosyVoice 3 / IndexTTS2 / Chatterbox worker interpreters
    # (defaults under /opt/*-venv in Docker images when present).
    cosyvoice_python: Path | None = None
    indextts_python: Path | None = None
    chatterbox_python: Path | None = None
    # Workers only load explicitly downloaded local directories. Their
    # revisions are recorded here and by GET /v1/providers.
    chatterbox_model_dir: Path | None = None
    chatterbox_model_revision: str = "5bb1f6e"
    qwen3_tts_model_dir: Path | None = None
    qwen3_tts_model_revision: str = "fd4b254"
    voxcpm2_python: Path | None = None
    voxcpm2_model_dir: Path | None = None
    voxcpm2_model_revision: str = VOXCPM2_REVISION

    # Reference transcription backend. "whisper" preserves the existing
    # in-process path; qwen3-asr requires an explicit worker + local model.
    reference_asr_provider: str = "whisper"
    qwen3_asr_python: Path | None = None
    qwen3_asr_model_dir: Path | None = None
    qwen3_asr_model_revision: str = "5eb1441"
    qwen3_aligner_model_dir: Path | None = None
    qwen3_aligner_model_revision: str = "c7cbfc2"

    # Comma-separated engine ids to enable for clone/synth in this deployment.
    enabled_engines: str = ""

    # Comma-separated engine ids to preload at startup (Modal: qwen3-tts).
    warmup_engines: str = ""

    # M7 polish
    log_format: str = "text"  # "text" or "json"
    watermark_enabled: bool = False
    watermark_strength: float = 0.004

    log_level: str = "info"

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]

    @property
    def db_path(self) -> Path:
        return self.data_dir / "voiceforge.sqlite3"

    @property
    def voices_dir(self) -> Path:
        return self.data_dir / "voices"

    @property
    def enabled_engine_ids(self) -> set[str] | None:
        ids = {e.strip() for e in self.enabled_engines.split(",") if e.strip()}
        return ids or None

    @property
    def warmup_engine_ids(self) -> list[str]:
        return [e.strip() for e in self.warmup_engines.split(",") if e.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
