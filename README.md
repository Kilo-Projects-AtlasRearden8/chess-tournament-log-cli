# Chess Tournament Game Log

A small, local-first Python CLI for chess players to log over-the-board tournament games, opponents, time controls, and results. Data lives in a local JSON file and can be exported to CSV. Includes Elo-style score and rating math, all tested and runnable offline.

Built by **Asdale Dynamics, LLC** (Indiana, formed Oct 2026) — practical tools for chess players, authors, and small business. Credit: Asdale Dynamics, LLC.

## Usage

Install in editable mode:

```bash
pip install -e .
```

Add a game from a tournament:

```bash
chess-log add --event "Friday Knight Swiss" --round 3 --opponent "M. Chen" --result draw --date 2026-11-14 --player-rating 1400 --opponent-rating 1420 --time-control "G/90+30"
```

List all logged games:

```bash
chess-log list
```

Show score and rating statistics:

```bash
chess-log stats
```

Export games to CSV:

```bash
chess-log export --out games.csv
```

Use a custom storage file (or set `CHESS_LOG_STORAGE`):

```bash
chess-log --storage /tmp/my-games.json add --event "Club Open" --round 1 --opponent "R. Park" --result win
```

## Commands

| Command | Purpose |
|---------|---------|
| `add` | Log a single game (event, round, opponent, result, date, color, ratings, time control, notes) |
| `list` | Print all logged games |
| `stats` | Show total games, tournament score, W/D/L record, and rating change |
| `export` | Write all games to a CSV file |

## Results

Use `--result win`, `--result draw`, or `--result loss`. Scores are win = 1, draw = 0.5, loss = 0.

## Storage

Games are stored locally as JSON at `~/.chess_tournament_log/games.json` by default. Override with `--storage` or the `CHESS_LOG_STORAGE` environment variable. Nothing is sent over the network; no accounts or API keys are needed.

## Tests

Run the test suite offline:

```bash
python -m pytest
```

Tests cover score points, Elo expected score and rating changes, model round-trips, JSON storage, and CSV export.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.
