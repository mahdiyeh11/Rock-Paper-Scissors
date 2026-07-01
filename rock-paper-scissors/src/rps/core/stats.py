"""Persist game statistics across runs as JSON.

Kept deliberately simple (no external DB dependency) so the project stays
easy to set up, while still demonstrating real persistence + aggregation.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Dict

DEFAULT_STATS_PATH = Path.home() / ".rps_stats.json"


@dataclass
class LifetimeStats:
    """Aggregated stats across all sessions ever played."""

    games_played: int = 0
    wins: int = 0
    losses: int = 0
    ties: int = 0
    rounds_by_variant: Dict[str, int] = field(default_factory=dict)

    def record_session(self, variant: str, wins: int, losses: int, ties: int) -> None:
        self.games_played += 1
        self.wins += wins
        self.losses += losses
        self.ties += ties
        self.rounds_by_variant[variant] = self.rounds_by_variant.get(variant, 0) + wins + losses + ties


def load_stats(path: Path = DEFAULT_STATS_PATH) -> LifetimeStats:
    """Load lifetime stats from disk, returning a fresh object if none exist
    or the file is corrupt."""
    if not path.exists():
        return LifetimeStats()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return LifetimeStats(**data)
    except (json.JSONDecodeError, TypeError):
        return LifetimeStats()


def save_stats(stats: LifetimeStats, path: Path = DEFAULT_STATS_PATH) -> None:
    """Write lifetime stats to disk as JSON."""
    path.write_text(json.dumps(asdict(stats), indent=2), encoding="utf-8")
