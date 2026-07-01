import pytest

from rps.core.choices import Variant
from rps.core.game import GameSession, InvalidChoiceError
from rps.core.strategies import RandomStrategy


def test_classic_rock_beats_scissors():
    session = GameSession(variant=Variant.CLASSIC, strategy=RandomStrategy())
    result = session.play_round("rock", computer_choice="scissors")
    assert result.outcome == "win"
    assert session.wins == 1


def test_classic_tie():
    session = GameSession(variant=Variant.CLASSIC, strategy=RandomStrategy())
    result = session.play_round("paper", computer_choice="paper")
    assert result.outcome == "tie"
    assert session.ties == 1


def test_classic_loss():
    session = GameSession(variant=Variant.CLASSIC, strategy=RandomStrategy())
    result = session.play_round("rock", computer_choice="paper")
    assert result.outcome == "loss"
    assert session.losses == 1


def test_invalid_choice_raises():
    session = GameSession(variant=Variant.CLASSIC, strategy=RandomStrategy())
    with pytest.raises(InvalidChoiceError):
        session.play_round("banana")


def test_extended_variant_lizard_beats_spock():
    session = GameSession(variant=Variant.EXTENDED, strategy=RandomStrategy())
    result = session.play_round("lizard", computer_choice="spock")
    assert result.outcome == "win"


def test_extended_variant_spock_beats_scissors():
    session = GameSession(variant=Variant.EXTENDED, strategy=RandomStrategy())
    result = session.play_round("spock", computer_choice="scissors")
    assert result.outcome == "win"


def test_history_is_recorded():
    session = GameSession(variant=Variant.CLASSIC, strategy=RandomStrategy())
    session.play_round("rock", computer_choice="scissors")
    session.play_round("paper", computer_choice="rock")
    assert session.history == ["rock", "paper"]


def test_win_rate_calculation():
    session = GameSession(variant=Variant.CLASSIC, strategy=RandomStrategy())
    session.play_round("rock", computer_choice="scissors")  # win
    session.play_round("rock", computer_choice="paper")  # loss
    assert session.win_rate == pytest.approx(0.5)


def test_win_rate_with_no_rounds_is_zero():
    session = GameSession(variant=Variant.CLASSIC, strategy=RandomStrategy())
    assert session.win_rate == 0.0
