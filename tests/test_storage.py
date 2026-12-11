"""Tests for JSON storage and CSV export using a temp file."""

import csv
import os

from chess_tournament_log.models import Game
from chess_tournament_log.storage import JSONStorage


def _sample_games():
    return [
        Game("Club Open", 1, "A. Rival", "win", "2026-01-05", player_rating=1400, opponent_rating=1380),
        Game("Club Open", 2, "B. Friend", "draw", "2026-01-05", player_rating=1400, opponent_rating=1410),
        Game("Club Open", 3, "C. Foe", "loss", "2026-01-06", player_rating=1400, opponent_rating=1450),
    ]


def test_save_and_load_round_trip(tmp_path):
    path = tmp_path / "games.json"
    storage = JSONStorage(str(path))
    games = _sample_games()
    storage.save(games)
    loaded = storage.load()
    assert len(loaded) == 3
    assert loaded[0].opponent == "A. Rival"
    assert loaded[0].result == "win"
    assert loaded[1].result == "draw"
    assert loaded[2].result == "loss"


def test_add_appends(tmp_path):
    path = tmp_path / "games.json"
    storage = JSONStorage(str(path))
    storage.add(_sample_games()[0])
    storage.add(_sample_games()[1])
    assert len(storage.all()) == 2


def test_missing_file_returns_empty(tmp_path):
    path = tmp_path / "does_not_exist.json"
    storage = JSONStorage(str(path))
    assert storage.all() == []


def test_export_csv(tmp_path):
    path = tmp_path / "games.json"
    out = tmp_path / "export.csv"
    storage = JSONStorage(str(path))
    for g in _sample_games():
        storage.add(g)
    storage.export_csv(storage.all(), str(out))
    assert os.path.exists(out)
    with open(out, newline="", encoding="utf-8") as handle:
        reader = list(csv.DictReader(handle))
    assert len(reader) == 3
    assert reader[0]["opponent"] == "A. Rival"
    assert reader[0]["score_points"] == "1.0"
    assert reader[1]["score_points"] == "0.5"
    assert reader[2]["score_points"] == "0.0"
