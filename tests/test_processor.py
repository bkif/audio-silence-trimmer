"""Tests for Audio Silence Trimmer."""

from silence_trim.processor import normalize_peak, trim_silence


def test_trim_and_normalize() -> None:
    samples = [0, 5, -10, 5000, -10000, 5000, 0, 0]
    trimmed = trim_silence(samples, threshold=100)
    assert trimmed == [5000, -10000, 5000]
    normed = normalize_peak(trimmed, target_peak=30000)
    assert max(abs(x) for x in normed) == 30000
