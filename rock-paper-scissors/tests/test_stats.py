from pathlib import Path

from rps.core.stats import LifetimeStats, load_stats, save_stats


def test_load_stats_returns_fresh_object_when_file_missing(tmp_path: Path):
    path = tmp_path / "stats.json"
    stats = load_stats(path)
    assert stats == LifetimeStats()


def test_save_and_load_roundtrip(tmp_path: Path):
    path = tmp_path / "stats.json"
    stats = LifetimeStats()
    stats.record_session("classic", wins=2, losses=1, ties=0)
    save_stats(stats, path)

    loaded = load_stats(path)
    assert loaded.games_played == 1
    assert loaded.wins == 2
    assert loaded.losses == 1
    assert loaded.rounds_by_variant == {"classic": 3}


def test_load_stats_handles_corrupt_file(tmp_path: Path):
    path = tmp_path / "stats.json"
    path.write_text("not valid json {{{", encoding="utf-8")
    stats = load_stats(path)
    assert stats == LifetimeStats()


def test_record_multiple_sessions_accumulates():
    stats = LifetimeStats()
    stats.record_session("classic", wins=1, losses=1, ties=1)
    stats.record_session("extended", wins=3, losses=0, ties=0)
    assert stats.games_played == 2
    assert stats.wins == 4
    assert stats.rounds_by_variant == {"classic": 3, "extended": 3}
