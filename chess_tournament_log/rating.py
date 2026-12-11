"""Rating mathematics (Elo-style expected score and rating change)."""

from __future__ import annotations


def expected_score(player_rating: int, opponent_rating: int) -> float:
    """Expected score for the player against the opponent (0 to 1)."""
    return 1.0 / (1.0 + 10.0 ** ((opponent_rating - player_rating) / 400.0))


def new_rating(
    player_rating: int,
    opponent_rating: int,
    result: str,
    k_factor: int = 32,
) -> tuple[float, float]:
    """Return (expected_score, new_rating) after a game.

    Uses the standard Elo update: new = old + K * (actual - expected).
    """
    from .models import GameResult

    actual = GameResult.points(result)
    expected = expected_score(player_rating, opponent_rating)
    updated = player_rating + k_factor * (actual - expected)
    return expected, updated


def rating_change(player_rating: int, opponent_rating: int, result: str, k_factor: int = 32) -> float:
    """Return the rating points gained or lost (positive = gain)."""
    _, updated = new_rating(player_rating, opponent_rating, result, k_factor)
    return updated - player_rating
