"""Tests for the Game model and score points."""

from chess_tournament_log.models import Game, GameResult


def test_points():
    assert GameResult.points("win") == 1.0
    assert GameResult.points("draw") == 0.5
    assert GameResult.points("loss") == 0.0


def test_game_score_points():
    assert Game("E", 1, "O", "win", "2026-01-01").score_points == 1.0
    assert Game("E", 1, "O", "draw", "2026-01-01").score_points == 0.5
    assert Game("E", 1, "O", "loss", "2026-01-01").score_points == 0.0


def test_round_normalization():
    g = Game("E", 1, "O", "win", "2026-01-01", player_color="W")
    assert g.player_color == "white"
    g = Game("E", 1, "O", "win", "2026-01-01", player_color="b")
    assert g.player_color == "black"


def test_invalid_result_raises():
    try:
        Game("E", 1, "O", "forfeit", "2026-01-01")
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for invalid result")


def test_round_trip_dict():
    g = Game("Club Open", 3, "A. Rival", "draw", "2026-03-05", player_rating=1400, opponent_rating=1420)
    back = Game.from_dict(g.to_dict())
    assert back.event == g.event
    assert back.round_number == g.round_number
    assert back.opponent == g.opponent
    assert back.result == g.result
    assert back.date == g.date
    assert back.player_rating == g.player_rating
    assert back.opponent_rating == g.opponent_rating
