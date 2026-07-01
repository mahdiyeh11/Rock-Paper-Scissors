# Rock Paper Scissors (+ Lizard Spock)

A Rock-Paper-Scissors game with a clean, testable architecture: pluggable
computer-opponent strategies, an optional "Lizard-Spock" rule set, persistent
lifetime statistics, and a full pytest suite wired into CI.

This started as a beginner exercise and was rebuilt to demonstrate separation
of concerns, the Strategy design pattern, and test-driven development.

## Features

- **Two rule sets**: classic Rock-Paper-Scissors, or the extended five-choice
  Rock-Paper-Scissors-Lizard-Spock variant.
- **Three computer opponent strategies** (Strategy pattern, easy to extend):
  - `random` — picks uniformly at random.
  - `last_move` — assumes you'll repeat your previous move and counters it.
  - `frequency_counter` — tracks your most frequent move so far and counters that.
- **Engine/UI separation**: `rps.core` contains zero `input()`/`print()` calls,
  so the game logic is independently testable and reusable by any front end.
- **Persistent lifetime stats**, stored as JSON in the user's home directory.
- **27 unit tests** covering game rules, all strategies, and stats persistence.
- **GitHub Actions CI** running the test suite on Python 3.9–3.12 on every push.

## Project Structure

```
rock-paper-scissors/
├── src/rps/
│   ├── core/
│   │   ├── choices.py     # Game variants and win/lose rule tables
│   │   ├── game.py        # GameSession engine (no I/O)
│   │   ├── strategies.py  # Computer opponent strategies
│   │   └── stats.py       # JSON-backed lifetime stats
│   └── cli/
│       └── main.py        # argparse-based command-line interface
├── tests/                  # pytest suite, mirrors the src/ layout
├── .github/workflows/ci.yml
├── pyproject.toml
└── requirements-dev.txt
```

## Requirements

- Python 3.9+

## Installation

```bash
git clone https://github.com/<your-username>/rock-paper-scissors.git
cd rock-paper-scissors
pip install -e .
pip install -r requirements-dev.txt   # only needed to run the test suite
```

## Usage

Interactive play (default: classic rules, random opponent):

```bash
rps
```

Choose the extended variant and a smarter opponent:

```bash
rps --variant extended --strategy frequency_counter
```

Play a fixed number of rounds non-interactively (useful for scripting/demos):

```bash
rps --rounds 5
```

All options:

```bash
rps --help
```

You can also run it without installing, directly from source:

```bash
PYTHONPATH=src python3 -m rps.cli.main
```

## Running Tests

```bash
pytest --cov=rps --cov-report=term-missing
```

## Design Notes

- **Rule tables instead of if/elif chains**: `choices.py` encodes "what beats
  what" as a data structure (`dict[str, set[str]]`), so adding a new variant
  is a matter of adding one entry, not rewriting conditional logic.
- **Strategy pattern for the opponent**: `ComputerStrategy` is an abstract
  base class; each concrete strategy only implements `choose()`. This made it
  easy to add `frequency_counter` and `last_move` without touching the game
  engine at all.
- **No I/O in `core`**: `GameSession.play_round()` takes the user's choice and
  optionally an injected computer choice (used heavily in tests), returning a
  plain `RoundResult` dataclass. This is what makes the whole engine testable
  without mocking `input()`/`print()`.

## Possible Next Steps

- A Tkinter or Pygame GUI front end reusing the same `rps.core` engine.
- A small Flask/FastAPI wrapper to expose the game over HTTP.
- A reinforcement-learning-based strategy that adapts move-by-move (a natural
  next step toward the machine learning track this project was built for).

## Learning Outcomes

Building this project involved:

1. Designing and applying the Strategy design pattern in Python.
2. Separating core logic from I/O for testability.
3. Writing a comprehensive `pytest` suite, including fixtures and edge cases.
4. Setting up a GitHub Actions CI pipeline with a build matrix.
5. Persisting application state to disk with JSON.
