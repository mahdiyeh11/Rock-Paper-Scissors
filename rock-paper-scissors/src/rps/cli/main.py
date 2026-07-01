"""Command-line interface for the Rock-Paper-Scissors game.

All actual game logic lives in ``rps.core`` — this module only handles
argument parsing, I/O, and wiring things together.
"""

from __future__ import annotations

import argparse

from rps.core.choices import Variant
from rps.core.game import GameSession, InvalidChoiceError
from rps.core.stats import load_stats, save_stats
from rps.core.strategies import STRATEGIES, get_strategy


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rps",
        description="Play Rock-Paper-Scissors (or the extended Lizard-Spock variant) against the computer.",
    )
    parser.add_argument(
        "--variant",
        choices=[v.value for v in Variant],
        default=Variant.CLASSIC.value,
        help="Which rule set to play (default: classic).",
    )
    parser.add_argument(
        "--strategy",
        choices=list(STRATEGIES.keys()),
        default="random",
        help="Computer opponent's decision strategy (default: random).",
    )
    parser.add_argument(
        "--rounds",
        type=int,
        default=None,
        help="Play a fixed number of rounds non-interactively, then exit (omit for interactive play).",
    )
    return parser


def get_user_choice(session: GameSession) -> str:
    """Prompt the user until they give a valid choice for the active variant."""
    valid = session.valid_choices()
    while True:
        raw = input(f"Enter your choice ({'/'.join(valid)}), or 'q' to quit: ").strip().lower()
        if raw == "q":
            raise KeyboardInterrupt
        if raw in valid:
            return raw
        print(f"Invalid choice. Please pick one of: {', '.join(valid)}")


def play_interactive(session: GameSession) -> None:
    print(f"Playing '{session.variant.value}' against the '{session.strategy.name}' strategy. "
          "Enter 'q' anytime to quit.\n")
    try:
        while True:
            user_choice = get_user_choice(session)
            result = session.play_round(user_choice)
            print(f"Computer chose: {result.computer_choice}")
            print(result.summary)
            print(f"Score — wins: {session.wins}, losses: {session.losses}, ties: {session.ties}\n")
    except KeyboardInterrupt:
        print("\nThanks for playing!")


def play_fixed_rounds(session: GameSession, rounds: int) -> None:
    try:
        for round_number in range(1, rounds + 1):
            user_choice = get_user_choice(session)
            result = session.play_round(user_choice)
            print(f"[Round {round_number}] You: {result.user_choice} | "
                  f"Computer: {result.computer_choice} | {result.summary}")
    except KeyboardInterrupt:
        print("\nQuitting early.")
    print(f"\nFinal score — wins: {session.wins}, losses: {session.losses}, ties: {session.ties} "
          f"(win rate: {session.win_rate:.0%})")


def main() -> None:
    args = build_parser().parse_args()
    session = GameSession(
        variant=Variant(args.variant),
        strategy=get_strategy(args.strategy),
    )

    try:
        if args.rounds:
            play_fixed_rounds(session, args.rounds)
        else:
            play_interactive(session)
    except InvalidChoiceError as exc:
        print(f"Error: {exc}")
        return

    lifetime = load_stats()
    lifetime.record_session(session.variant.value, session.wins, session.losses, session.ties)
    save_stats(lifetime)
    print(f"\nLifetime stats — games played: {lifetime.games_played}, "
          f"wins: {lifetime.wins}, losses: {lifetime.losses}, ties: {lifetime.ties}")


if __name__ == "__main__":
    main()
