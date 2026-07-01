"""Strategies the computer opponent can use to pick its move.

Implemented using the Strategy design pattern: ``ComputerStrategy`` defines a
common interface, and concrete strategies plug in different decision logic.
This makes it trivial to add new opponent "personalities" later (e.g. a
minimax-based one) without changing the game engine.
"""

from __future__ import annotations

import random
from abc import ABC, abstractmethod
from collections import Counter
from typing import List

from rps.core.choices import Variant, get_choices


class ComputerStrategy(ABC):
    """Base interface for a computer move-selection strategy."""

    name: str = "base"

    @abstractmethod
    def choose(self, variant: Variant, history: List[str]) -> str:
        """Return the computer's choice.

        :param variant: Active game variant.
        :param history: List of the *user's* previous choices, oldest first.
        """
        raise NotImplementedError


class RandomStrategy(ComputerStrategy):
    """Picks a uniformly random valid choice. The classic, unbeatable-by-pattern baseline."""

    name = "random"

    def choose(self, variant: Variant, history: List[str]) -> str:
        return random.choice(sorted(get_choices(variant)))


class FrequencyCounterStrategy(ComputerStrategy):
    """Predicts the user will repeat their most frequent past choice, and
    picks the move that beats it.

    Falls back to a random choice if there isn't enough history yet, or if
    the win relation for the variant doesn't yield a unique counter (handled
    generically by scanning all choices).
    """

    name = "frequency_counter"

    def __init__(self, min_history: int = 3) -> None:
        self.min_history = min_history

    def choose(self, variant: Variant, history: List[str]) -> str:
        from rps.core.choices import beats  # local import avoids a cycle

        if len(history) < self.min_history:
            return random.choice(sorted(get_choices(variant)))

        most_common_choice, _ = Counter(history).most_common(1)[0]
        counters = [c for c in get_choices(variant) if beats(variant, c, most_common_choice)]
        return random.choice(sorted(counters)) if counters else random.choice(sorted(get_choices(variant)))


class LastMoveStrategy(ComputerStrategy):
    """Assumes the user will repeat their very last move, and counters it."""

    name = "last_move"

    def choose(self, variant: Variant, history: List[str]) -> str:
        from rps.core.choices import beats

        if not history:
            return random.choice(sorted(get_choices(variant)))

        last_choice = history[-1]
        counters = [c for c in get_choices(variant) if beats(variant, c, last_choice)]
        return random.choice(sorted(counters)) if counters else random.choice(sorted(get_choices(variant)))


STRATEGIES = {
    RandomStrategy.name: RandomStrategy,
    FrequencyCounterStrategy.name: FrequencyCounterStrategy,
    LastMoveStrategy.name: LastMoveStrategy,
}


def get_strategy(name: str) -> ComputerStrategy:
    """Factory: look up a strategy by name."""
    try:
        return STRATEGIES[name]()
    except KeyError as exc:
        valid = ", ".join(STRATEGIES)
        raise ValueError(f"Unknown strategy '{name}'. Valid options: {valid}") from exc
