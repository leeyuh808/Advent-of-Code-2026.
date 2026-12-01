"""Create the code, tests, notes and local input files for one day.

Usage: python -m tools.new_day 2
"""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def create_day(day: int) -> list[Path]:
    """Create missing files only; never replace an existing day's work."""
    if not 1 <= day <= 25:
        raise ValueError("Day must be between 1 and 25.")

    mapping = {
        ROOT / "days" / f"day{day:02d}.py": "day.py.tmpl",
        ROOT / "tests" / f"test_day{day:02d}.py": "test_day.py.tmpl",
        ROOT / "notes" / f"day{day:02d}.md": "notes.md.tmpl",
    }
    created: list[Path] = []

    for target, template_name in mapping.items():
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            continue
        template = (ROOT / "templates" / template_name).read_text(encoding="utf-8")
        target.write_text(template.format(day=day), encoding="utf-8")
        created.append(target)

    for folder in ("inputs", "examples"):
        target = ROOT / folder / f"day{day:02d}.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            target.touch()
            created.append(target)

    return created


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a new day without overwriting your work")
    parser.add_argument("day", type=int, help="Puzzle day (1–25)")
    args = parser.parse_args()

    try:
        created = create_day(args.day)
    except ValueError as exc:
        parser.error(str(exc))

    if created:
        print(f"Day {args.day:02d}: created {len(created)} file(s):")
        for path in created:
            print(f"  {path.relative_to(ROOT)}")
    else:
        print(f"Day {args.day:02d}: files already exist; nothing was overwritten.")
    print(f"Next: open days/day{args.day:02d}.py and add your input to inputs/day{args.day:02d}.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
