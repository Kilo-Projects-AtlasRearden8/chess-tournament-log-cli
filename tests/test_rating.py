"""Tests for rating mathematics."""

from chess_tournament_log.rating import expected_score, new_rating, rating_change


def test_expected_score_equal_ratings():
    assert expected_score(1500, 1500) == 0.5


def test_expected_score_higher_rated_favorite():
    assert expected_score(1600, 1400) > 0.5
    assert expected_score(1400, 1600) < 0.5


def test_rating_change_win_against_stronger():
    change = rating_change(1500, 1600, "win")
    assert change > 0


def test_rating_change_loss_against_weaker():
    change = rating_change(1600, 1400, "loss")
    assert change < 0


def test_rating_change_draw_equal_ratings_is_zero():
    assert rating_change(1500, 1500, "draw") == 0.0


def test_new_rating_returns_expected_and_updated():
    expected, updated = new_rating(1500, 1500, "win")
    assert expected == 0.5
    assert updated == 1500 + 32 * (1.0 - 0.5)
