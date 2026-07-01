import random

from rps.core.choices import Variant, get_choices
from rps.core.strategies import (
    FrequencyCounterStrategy,
    LastMoveStrategy,
    RandomStrategy,
    get_strategy,
)


def test_random_strategy_returns_valid_choice():
    strategy = RandomStrategy()
    choice = strategy.choose(Variant.CLASSIC, history=[])
    assert choice in get_choices(Variant.CLASSIC)


def test_frequency_counter_falls_back_when_history_too_short():
    strategy = FrequencyCounterStrategy(min_history=3)
    choice = strategy.choose(Variant.CLASSIC, history=["rock"])
    assert choice in get_choices(Variant.CLASSIC)


def test_frequency_counter_counters_most_common_choice():
    random.seed(42)
    strategy = FrequencyCounterStrategy(min_history=3)
    # user has played "rock" most often -> computer should pick something that beats rock
    history = ["rock", "rock", "paper", "rock"]
    choice = strategy.choose(Variant.CLASSIC, history=history)
    assert choice == "paper"  # paper is the only classic choice that beats rock


def test_last_move_strategy_counters_last_choice():
    strategy = LastMoveStrategy()
    choice = strategy.choose(Variant.CLASSIC, history=["scissors"])
    assert choice == "rock"  # rock beats scissors


def test_last_move_strategy_handles_empty_history():
    strategy = LastMoveStrategy()
    choice = strategy.choose(Variant.CLASSIC, history=[])
    assert choice in get_choices(Variant.CLASSIC)


def test_get_strategy_factory_returns_correct_type():
    assert isinstance(get_strategy("random"), RandomStrategy)
    assert isinstance(get_strategy("last_move"), LastMoveStrategy)
    assert isinstance(get_strategy("frequency_counter"), FrequencyCounterStrategy)


def test_get_strategy_factory_raises_on_unknown_name():
    import pytest

    with pytest.raises(ValueError):
        get_strategy("not_a_real_strategy")
