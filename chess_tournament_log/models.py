"""Data model for a logged chess game."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Iterable


class GameResult:
    """Result of a game from the logged player's perspective."""

    WIN = "win"
    DRAW = "draw"
    LOSS = "loss"

    CHOICES = (WIN, DRAW, LOSS)

    @classmethod
    def points(cls, result: str) -> float:
        """Tournament score points for a result (win=1, draw=0.5, loss=0)."""
        if result == cls.WIN:
            return 1.0
        if result == cls.DRAW:
            return 0.5
        if result == cls.LOSS:
            return 0.0
        raise ValueError(f"unknown result: {result!r}")


@dataclass
class Game:
    """A single over-the-board chess game."""

    event: str
    round_number: int
    opponent: str
    result: str
    date: str
    player_color: str = "unknown"
    player_rating: int | None = None
    opponent_rating: int | None = None
    time_control: str = "unknown"
    notes: str = ""

    def __post_init__(self) -> None:
        if self.result not in GameResult.CHOICES:
            raise ValueError(f"result must be one of {GameResult.CHOICES}, got {self.result!r}")
        if self.player_color.lower() not in ("w", "b", "white", "black", "unknown"):
            raise ValueError(f"invalid player color: {self.player_color!r}")
        try:
            datetime.strptime(self.date, "%Y-%m-%d")
        except ValueError as exc:
            raise ValueError(f"date must be YYYY-MM-DD, got {self.date!r}") from exc
        if self.round_number < 1:
            raise ValueError("round_number must be >= 1")
        self.player_color = self.player_color.lower()
        if self.player_color in ("w", "white"):
            self.player_color = "white"
        elif self.player_color in ("b", "black"):
            self.player_color = "black"

    @property
    def score_points(self) -> float:
        return GameResult.points(self.result)

    def to_dict(self) -> dict:
        return {
            "event": self.event,
            "round_number": self.round_number,
            "opponent": self.opponent,
            "result": self.result,
            "date": self.date,
            "player_color": self.player_color,
            "player_rating": self.player_rating,
            "opponent_rating": self.opponent_rating,
            "time_control": self.time_control,
            "notes": self.notes,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Game":
        return cls(
            event=data["event"],
            round_number=int(data["round_number"]),
            opponent=data["opponent"],
            result=data["result"],
            date=data["date"],
            player_color=data.get("player_color", "unknown"),
            player_rating=data.get("player_rating"),
            opponent_rating=data.get("opponent_rating"),
            time_control=data.get("time_control", "unknown"),
            notes=data.get("notes", ""),
        )

    def __iter__(self) -> Iterable:
        yield from self.to_dict().items()


def today() -> str:
    return date.today().isoformat()
