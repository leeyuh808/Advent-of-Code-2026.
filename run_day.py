"""Run one day's puzzle solution on a local input file.

Usage: python -m tools.run_day 1 --part 1
"""

from __future__ import annotations

import argparse
import importlib
from pathlib import Path
from time import perf_counter

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser(description="Run an Advent of Code 2026 solution")
    parser.add_argument("day", type=int, help="Puzzle day (1–25)")
    parser.add_argument("--part", choices=("1", "2", "both"), default="both")
    parser.add_argument("--input", type=Path, default=None, help="Custom input file path")
    args = parser.parse_args()

    if not 1 <= args.day <= 25:
        parser.error("Day must be between 1 and 25")

    module_name = f"days.day{args.day:02d}"
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError as exc:
        if exc.name != module_name:
            raise
        parser.error(f"No solution file for Day {args.day:02d}. Run: python -m tools.new_day {args.day}")

    input_path = args.input or ROOT / "inputs" / f"day{args.day:02d}.txt"
    if not input_path.is_file():
        parser.error(f"Input not found: {input_path}. Copy your personal input there first.")

    raw = input_path.read_text(encoding="utf-8")
    if not raw:
        parser.error(f"Input file is empty: {input_path}. Paste your personal input first.")

    parts = ("1", "2") if args.part == "both" else (args.part,)
    print(f"Advent of Code 2026 — Day {args.day:02d}")
    for part in parts:
        func = getattr(module, f"solve_part{part}", None)
        if func is None:
            print(f"Part {part}: function missing")
            continue
        start = perf_counter()
        try:
            result = func(raw)
        except NotImplementedError:
            print(f"Part {part}: not implemented yet")
            continue
        seconds = perf_counter() - start
        print(f"Part {part}: {result}  ({seconds:.4f}s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
