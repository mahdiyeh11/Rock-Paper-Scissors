"""Game variants and their win/lose rules.

This module defines the two supported game variants:
    * Classic: Rock, Paper, Scissors (3 choices)
    * Extended: Rock, Paper, Scissors, Lizard, Spock (5 choices)

Each variant is represented as a mapping of "choice -> set of choices it beats".
Using an explicit rule table (instead of hardcoded if/elif chains) means new
variants can be added without touching any game logic.
"""

from __future__ import annotations

from enum import Enum
from typing import Dict, Set


class Variant(str, Enum):
    """Supported game variants."""

    CLASSIC = "classic"
    EXTENDED = "extended"


# Each entry maps a choice to the set of choices it defeats.
_RULES: Dict[Variant, Dict[str, Set[str]]] = {
    Variant.CLASSIC: {
        "rock": {"scissors"},
        "paper": {"rock"},
        "scissors": {"paper"},
    },
    Variant.EXTENDED: {
        "rock": {"scissors", "lizard"},
        "paper": {"rock", "spock"},
        "scissors": {"paper", "lizard"},
        "lizard": {"spock", "paper"},
        "spock": {"rock", "scissors"},
    },
}


def get_choices(variant: Variant) -> Set[str]:
    """Return the set of valid choices for a given variant."""
    return set(_RULES[variant].keys())


def beats(variant: Variant, a: str, b: str) -> bool:
    """Return True if choice ``a`` defeats choice ``b`` under ``variant``."""
    return b in _RULES[variant][a]
