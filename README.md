# Cairn — a tiny checkers engine

[![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/qsx985985-design/tiny-checkers-entry/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/qsx985985-design/tiny-checkers-entry/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

Cairn is a checkers engine in one file of Python (`main.py`, under 4 KB):
a fixed-node-budget alpha-beta search with quiescence through forced
captures, a transposition table, capture-first move ordering and a
piece-square evaluation. It plays through the make.fun env, one move at
a time, and is fully deterministic: every move comes from the position,
the game's moves and the trial seed alone — a fixed node budget, never
a clock, no unseeded randomness.

## Play

`main.py` talks to the env at `MAKEFUN_ENV_URL`: `POST /game {}` serves
the game in play, `POST /move {"game": n, "move": "c3d4"}` plays a move,
and the loop ends when the env answers `{"status": "done"}`.

## License

MIT — see LICENSE.
