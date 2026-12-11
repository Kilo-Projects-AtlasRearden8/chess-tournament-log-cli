"""Local JSON storage for chess games plus CSV export."""

from __future__ import annotations

import csv
import json
import os
from typing import Iterable

from .models import Game

DEFAULT_DIR = os.path.join(os.path.expanduser("~"), ".chess_tournament_log")
DEFAULT_PATH = os.path.join(DEFAULT_DIR, "games.json")

CSV_FIELDNAMES = [
    "date",
    "event",
    "round_number",
    "opponent",
    "result",
    "player_color",
    "player_rating",
    "opponent_rating",
    "time_control",
    "score_points",
    "notes",
]


class JSONStorage:
    """Read/write games to a local JSON file."""

    def __init__(self, path: str = DEFAULT_PATH) -> None:
        self.path = path

    def _ensure_dir(self) -> None:
        directory = os.path.dirname(self.path)
        if directory and not os.path.isdir(directory):
            os.makedirs(directory, exist_ok=True)

    def load(self) -> list[Game]:
        if not os.path.exists(self.path):
            return []
        with open(self.path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, list):
            return []
        return [Game.from_dict(item) for item in data]

    def save(self, games: Iterable[Game]) -> None:
        self._ensure_dir()
        payload = [game.to_dict() for game in games]
        with open(self.path, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2)

    def add(self, game: Game) -> list[Game]:
        games = self.load()
        games.append(game)
        self.save(games)
        return games

    def all(self) -> list[Game]:
        return self.load()

    def export_csv(self, games: Iterable[Game], out_path: str) -> str:
        rows = []
        for game in games:
            data = game.to_dict()
            data["score_points"] = game.score_points
            rows.append(data)
        directory = os.path.dirname(out_path)
        if directory and not os.path.isdir(directory):
            os.makedirs(directory, exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=CSV_FIELDNAMES, extrasaction="ignore")
            writer.writeheader()
            for row in rows:
                writer.writerow(row)
        return out_path
