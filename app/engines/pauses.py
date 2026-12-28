"""Conservative internal pause control for mono speech. Times are measured in 10 ms frames."""

import numpy as np


def quiet_gaps(audio: np.ndarray, rate: int) -> list[tuple[int, int]]:
    """Find quiet intervals bounded by speech. Keep outer padding and low-level recordings."""
    hop = max(1, round(rate / 100))
    n = len(audio) // hop
    if n < 3:
        return []
    frames = audio[: n * hop].reshape(n, hop).astype(np.float64)
    rms = np.sqrt(np.mean(frames**2, axis=1))
    threshold = min(0.003, 0.015 * float(rms.max()))
    loud = np.flatnonzero(rms >= threshold)
    return [
        ((int(a) + 1) * hop, int(b) * hop)
        for a, b in zip(loud[:-1], loud[1:], strict=True)
        if b > a + 1
    ]


def shorten_pauses(audio: np.ndarray, rate: int, limit_ms: int | None) -> np.ndarray:
    """Keep both edges of a quiet gap and crossfade at its center."""
    if limit_ms is None:
        return audio
    if not 200 <= limit_ms <= 1500:
        raise ValueError("Pause target must be between 200 and 1500 milliseconds")
    keep = round(rate * limit_ms / 1000)
    width = max(1, round(rate * 0.008))
    ramp = np.linspace(0, 1, width, dtype=audio.dtype)
    parts = []
    cursor = 0
    for start, stop in quiet_gaps(audio, rate):
        cut = stop - start - keep
        if cut < round(rate * 0.09):
            continue
        left = start + (keep - width) // 2
        right = left + cut
        parts.extend(
            (
                audio[cursor:left],
                audio[left : left + width] * (1 - ramp)
                + audio[right : right + width] * ramp,
            )
        )
        cursor = right + width
    if not parts:
        return audio
    parts.append(audio[cursor:])
    return np.concatenate(parts)
