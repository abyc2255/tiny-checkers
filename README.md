# Tiny Checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/abyc2255/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/abyc2255/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

An 8x8 English draughts engine in a single Python file under 4 KB: alpha-beta
search with capture quiescence and a transposition table, a fixed 20,000-node
budget per move, fully deterministic.

Built for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201):
the strongest checkers engine in 4 KB of Python.

## Run

Set `MAKEFUN_ENV_URL` to the game environment and run `python3 main.py`.
The engine plays through the env's HTTP API (`/game`, `/move`) until the trial
ends. No model calls, no clock in the search, no unseeded randomness.
