# Advent of Code 2026 | Python, Algorithms & Quantitative Thinking

My solutions and learning notes for [Advent of Code 2026](https://adventofcode.com/2026), a series of daily programming puzzles.

I'm taking part to become a more confident **Python programmer and analytical problem-solver**, with a longer-term goal of working in **buy-side systematic quantitative research**, particularly where **machine learning and predictive modelling** are used to study financial markets and inform investment decisions.

This repository is both a record of the puzzles I solve and a record of *how my thinking develops* along the way.

## Why I'm Doing This

I'm interested in the intersection of **mathematics, programming, data and financial markets**. I'm building a foundation in data science and working with equity-market data, but I also want to become better at the kind of independent, technical problem-solving that quantitative research requires.

What appeals to me about Advent of Code is that each puzzle starts with an unfamiliar problem. I have to work out what matters, choose a representation, turn an idea into code, test my assumptions and sometimes find a more efficient approach. That process is what I want to practise.

### What I Hope to Develop

- **Python fluency:** Write solutions independently and become comfortable using functions, lists, dictionaries, sets and other core tools.
- **Algorithmic thinking:** Break unfamiliar problems into smaller steps and recognise useful patterns, data structures and algorithms.
- **Computational efficiency:** Learn to compare approaches using time and space complexity, rather than stopping at the first working answer.
- **Debugging and testing:** Use examples and edge cases to challenge assumptions and understand why code works or fails.
- **Mathematical reasoning:** Strengthen logical thinking and the ability to translate mathematical ideas into computational solutions.
- **Technical communication:** Explain my approach clearly, including trade-offs and lessons learned.
- **Consistency:** Make regular, measurable progress rather than relying on occasional long study sessions.

I'm not trying to optimise solely for the fastest completion time. **Understanding, independence and improvement matter more to me than speed.**

## How This Connects to Quantitative Research

My longer-term ambition is to become a **Machine Learning Quantitative Researcher**, developing predictive models and systematic approaches to analysing financial markets.

Advent of Code is not a machine-learning or trading-strategy competition. The puzzles won't, on their own, teach me statistical inference, financial modelling or how to build profitable investment strategies.

However, the underlying problem-solving skills are highly relevant to the computational side of quantitative research.

| Skill Practised | Application in Quantitative Research |
|---|---|
| Algorithmic problem-solving | Translating research questions into reproducible computational methods |
| Python programming | Developing research pipelines, models and backtesting tools |
| Data structures | Efficiently organising and processing financial market data |
| Computational efficiency | Optimising calculations, simulations and large-scale analysis |
| Mathematical reasoning | Turning mathematical concepts into working algorithms |
| Debugging and testing | Identifying implementation errors and validating research outputs |
| Pattern recognition | Recognising useful structures in data and computational problems |
| Technical communication | Clearly explaining research methodologies and results |

I hope the habit of moving from **problem → reasoning → implementation → testing → reflection** will transfer into future projects involving financial time series, machine-learning models and systematic investment strategies.

Alongside this competition, I intend to continue developing my understanding of:

- Linear algebra and calculus
- Probability and statistics
- Machine learning and predictive modelling
- Optimisation techniques
- Financial markets and time-series analysis
- Quantitative strategy development and backtesting

Advent of Code is one part of that broader learning journey.

## My Approach to Each Challenge

Rather than simply completing each puzzle, I want to understand the reasoning behind the solution and document my progress.

### 1. Understand the Problem

Read the challenge carefully, identify the inputs, expected outputs and constraints, and break the problem into smaller components.

### 2. Develop an Approach

Think through possible solutions before coding. Where useful, solve a smaller example manually to understand the logic.

### 3. Implement in Python

Translate the approach into working Python code, prioritising correctness, clarity and independent problem-solving.

### 4. Test and Debug

Validate the solution against the provided examples, consider edge cases and investigate unexpected behaviour.

### 5. Evaluate Efficiency

Review the solution's time and space complexity and explore whether a more efficient algorithm or data structure could be used.

### 6. Reflect on Learning

Document the concepts encountered, challenges faced, improvements made and any genuine connections to quantitative research.

The goal is to build an understanding of **why a solution works**, not simply produce the correct answer.

## Repository Structure

```text
advent-of-code-2026/
│
├── days/
│   └── day01.py          # Daily Python solutions
│
├── tests/
│   └── test_day01.py     # Tests and edge cases
│
├── notes/
│   └── day01.md          # Daily learning reflections
│
├── inputs/               # Personal puzzle inputs (not committed)
├── examples/             # Local examples (not committed)
│
├── templates/            # Reusable daily templates
│
├── tools/
│   ├── new_day.py        # Generate files for a new day
│   └── run_day.py        # Run daily solutions
│
├── .github/workflows/    # Automated testing
├── .gitignore
├── pyproject.toml
├── requirements-dev.txt
└── README.md
```

## Running the Solutions

### Requirements

- Python 3.11+
- pytest for testing
- Git for version control

### 1. Set Up the Environment

Windows (PowerShell):

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

If PowerShell blocks activation, run `.venv\Scripts\python.exe` in place of `python`.

### 2. Run a Daily Solution

After saving your personal puzzle input in `inputs/day01.txt`:

```bash
python -m tools.run_day 1 --part 1
python -m tools.run_day 1 --part 2
```

For **Day 1: Dusty Shed**, the downloaded starter ZIP already includes your private input in `inputs/day01.txt`, the puzzle's numerical example in `examples/day01.txt`, and a working test target. The Python functions are intentionally unfinished so I can solve them myself.

### 3. Run Tests

```bash
python -m pytest -q
```

The Day 1 Part 1 example expects `186276`. That test is skipped until the Part 1 solution is implemented. Other days' example tests are initially skipped until local examples and expected answers are supplied.

### 4. Generate the Next Day

```bash
python -m tools.new_day 2
```

This automatically creates:

- `days/day02.py`
- `tests/test_day02.py`
- `notes/day02.md`
- Local input and example files

The same workflow can be repeated for each challenge. Existing work isn't overwritten.

## Day 1 — Dusty Shed

- [Official puzzle](https://adventofcode.com/2026/day/1)
- [Python solution](days/day01.py)
- [Tests](tests/test_day01.py)
- [Learning journal](notes/day01.md)

My first task is to identify the three most frequent IDs in an inventory and multiply them. I will write the code myself, test it against the example, and reflect on the data structures and computational complexity involved.

## Progress Tracker

I'll track my progress throughout the competition, including the key concepts and techniques learned from each puzzle.

| Day | Part 1 | Part 2 | Key Learning |
|---|:---:|:---:|---|
| [01](days/day01.py) | ⬜ | ⬜ | To be completed |

As I progress, I'll update this table and my daily notes.

My progress is measured not just by the number of puzzles completed, but by **what I can explain, implement and improve independently afterwards**.

## Learning Reflections

Each challenge has an accompanying Markdown file in [`notes/`](notes/) where I document:

- My initial understanding of the problem
- The approach and algorithm I selected
- The reasoning behind my implementation
- Time and space complexity
- Challenges, mistakes and debugging
- Alternative approaches or improvements
- New programming or mathematical concepts
- Potential applications to quantitative research

This allows the repository to demonstrate my technical development rather than simply present completed solutions.

## Fair Participation and Attribution

This repository contains my own Python implementations, tests and explanations.

It does not reproduce Advent of Code puzzle descriptions or personal puzzle inputs **in version control**. Local `inputs/*.txt` and `examples/*.txt` files are excluded by `.gitignore`. The downloadable starter ZIP contains these files for my own local use; they should not be committed to a public repository.

All Advent of Code puzzles and related content belong to their creator, [Eric Wastl](https://was.tl/).

My intention is to solve the puzzles independently, using documentation and educational resources to deepen my understanding rather than outsource the problem-solving process. Any private leaderboard rules regarding external assistance will be respected.

---

## The Bigger Picture

For me, Advent of Code 2026 is more than a December programming challenge.

It's an opportunity to become a more confident programmer, strengthen my mathematical and algorithmic reasoning, and develop the discipline to approach unfamiliar problems systematically.

These are skills I want to carry forward into more advanced work involving **machine learning, quantitative modelling and systematic investment research**.

**The goal isn't just to write better code. It's to become a better technical thinker.**
