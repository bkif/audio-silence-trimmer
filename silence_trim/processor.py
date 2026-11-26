"""PCM silence trimmer and peak normalizer."""

from __future__ import annotations

import struct
from typing import List
import wave


def trim_silence(samples: List[int], threshold: int = 200) -> List[int]:
    start = 0
    while start < len(samples) and abs(samples[start]) < threshold:
        start += 1
    end = len(samples)
    while end > start and abs(samples[end - 1]) < threshold:
        end -= 1
    return samples[start:end]


def normalize_peak(samples: List[int], target_peak: int = 30000) -> List[int]:
    if not samples:
        return []
    peak = max(abs(s) for s in samples)
    if peak == 0:
        return list(samples)
    scale = target_peak / peak
    return [max(-32768, min(32767, int(s * scale))) for s in samples]


def process_wav(in_path: str, out_path: str, threshold: int = 200) -> int:
    with wave.open(in_path, "rb") as wf:
        params = wf.getparams()
        raw = wf.readframes(wf.getnframes())
    count = len(raw) // 2
    samples = list(struct.unpack(f"<{count}h", raw))
    trimmed = normalize_peak(trim_silence(samples, threshold))
    with wave.open(out_path, "wb") as wf:
        wf.setparams(params)
        wf.writeframes(struct.pack(f"<{len(trimmed)}h", *trimmed))
    return len(trimmed)
