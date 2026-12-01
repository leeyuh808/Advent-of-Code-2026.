"""Example-based checks for Advent of Code 2026 Day 1.

The numerical example is stored locally in examples/day01.txt and
excluded from version control. Do not commit AoC input files.
"""

from pathlib import Path

import pytest

from days.day01 import solve_part1, solve_part2

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE_FILE = ROOT / "examples" / "day01.txt"
EXPECTED_PART1 = 186276  # Public example result supplied in the puzzle.
EXPECTED_PART2: int | str | None = None  # Fill in after unlocking Part 2.


def test_functions_exist() -> None:
    assert callable(solve_part1)
    assert callable(solve_part2)


def test_part1_example() -> None:
    if not EXAMPLE_FILE.exists():
        pytest.skip("Local example input is not committed to Git")
    try:
        actual = solve_part1(EXAMPLE_FILE.read_text(encoding="utf-8"))
    except NotImplementedError:
        pytest.skip("Implement solve_part1 to activate the Part 1 example test")
    assert actual == EXPECTED_PART1


def test_part2_example() -> None:
    if EXPECTED_PART2 is None or not EXAMPLE_FILE.exists():
        pytest.skip("Part 2 example and expected answer are not ready yet")
    try:
        actual = solve_part2(EXAMPLE_FILE.read_text(encoding="utf-8"))
    except NotImplementedError:
        pytest.skip("Implement solve_part2 to activate the Part 2 example test")
    assert actual == EXPECTED_PART2


# Once Part 1 works, add your own short edge-case tests here.
