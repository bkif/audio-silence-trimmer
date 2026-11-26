"""CLI for Audio Silence Trimmer."""

from __future__ import annotations

import argparse
from silence_trim.processor import process_wav


def main() -> int:
    parser = argparse.ArgumentParser(prog="silence-trim")
    parser.add_argument("input_wav")
    parser.add_argument("output_wav")
    parser.add_argument("--threshold", type=int, default=200)
    args = parser.parse_args()
    n = process_wav(args.input_wav, args.output_wav, args.threshold)
    print(f"Wrote {n} samples to {args.output_wav}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
