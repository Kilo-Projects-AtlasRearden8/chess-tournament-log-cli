"""Command-line interface for the chess tournament game log."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

from .models import Game, GameResult, today
from .rating import rating_change
from .storage import CSV_FIELDNAMES, DEFAULT_PATH, JSONStorage


def _storage_from_args(args: argparse.Namespace) -> JSONStorage:
    path = getattr(args, "storage", None) or os_env_path()
    return JSONStorage(path)


def os_env_path() -> str:
    import os

    return os.environ.get("CHESS_LOG_STORAGE", DEFAULT_PATH)


def cmd_add(args: argparse.Namespace) -> int:
    storage = _storage_from_args(args)
    game = Game(
        event=args.event,
        round_number=args.round,
        opponent=args.opponent,
        result=args.result,
        date=args.date or today(),
        player_color=args.color,
        player_rating=args.player_rating,
        opponent_rating=args.opponent_rating,
        time_control=args.time_control,
        notes=args.notes,
    )
    storage.add(game)
    print(f"Logged {args.result} vs {args.opponent} (round {args.round}, {args.event}).")
    if args.player_rating is not None and args.opponent_rating is not None:
        change = rating_change(args.player_rating, args.opponent_rating, args.result)
        print(f"Rating change: {change:+.1f} points.")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    storage = _storage_from_args(args)
    games = storage.all()
    if not games:
        print("No games logged yet.")
        return 0
    for idx, game in enumerate(games, start=1):
        ratings = ""
        if game.player_rating is not None and game.opponent_rating is not None:
            ratings = f" ({game.player_rating} vs {game.opponent_rating})"
        print(
            f"{idx}. {game.date} | {game.event} R{game.round_number} | "
            f"{game.opponent} | {game.result} | {game.time_control}{ratings}"
        )
    return 0


def cmd_stats(args: argparse.Namespace) -> int:
    storage = _storage_from_args(args)
    games = storage.all()
    if not games:
        print("No games logged yet.")
        return 0
    total = len(games)
    score = sum(g.score_points for g in games)
    wins = sum(1 for g in games if g.result == GameResult.WIN)
    draws = sum(1 for g in games if g.result == GameResult.DRAW)
    losses = sum(1 for g in games if g.result == GameResult.LOSS)
    print(f"Games: {total}")
    print(f"Score: {score:.1f} / {total} ({wins}W {draws}D {losses}L)")
    rated = [g for g in games if g.player_rating is not None and g.opponent_rating is not None]
    if rated:
        total_change = sum(
            rating_change(g.player_rating or 0, g.opponent_rating or 0, g.result) for g in rated
        )
        print(f"Rating change (K=32): {total_change:+.1f} over {len(rated)} rated games.")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    storage = _storage_from_args(args)
    games = storage.all()
    storage.export_csv(games, args.out)
    print(f"Exported {len(games)} games to {args.out}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="chess-log",
        description="Log over-the-board chess tournament games locally (JSON storage, CSV export).",
    )
    parser.add_argument(
        "--storage",
        default=None,
        help="Path to the JSON storage file (default: ~/.chess_tournament_log/games.json, "
        "or CHESS_LOG_STORAGE env var).",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add a game")
    p_add.add_argument("--event", required=True)
    p_add.add_argument("--round", type=int, required=True)
    p_add.add_argument("--opponent", required=True)
    p_add.add_argument("--result", required=True, choices=GameResult.CHOICES)
    p_add.add_argument("--date", default=None, help="YYYY-MM-DD (default: today)")
    p_add.add_argument("--color", default="unknown", help="w/b/white/black/unknown")
    p_add.add_argument("--player-rating", type=int, default=None)
    p_add.add_argument("--opponent-rating", type=int, default=None)
    p_add.add_argument("--time-control", default="unknown")
    p_add.add_argument("--notes", default="")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="List logged games")
    p_list.set_defaults(func=cmd_list)

    p_stats = sub.add_parser("stats", help="Show score and rating statistics")
    p_stats.set_defaults(func=cmd_stats)

    p_export = sub.add_parser("export", help="Export games to CSV")
    p_export.add_argument("--out", required=True, help="Output CSV path")
    p_export.set_defaults(func=cmd_export)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
