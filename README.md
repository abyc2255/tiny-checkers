# Tiny Checkers

[![make.fun](https://img.shields.io/badge/make.fun-tiny--checkers-blue)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

An 8x8 English draughts engine in a single Python file under 4 KB: alpha-beta
search with capture quiescence and a transposition table, a fixed 20,000-node
budget per move, fully deterministic.

Built for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201):
the strongest checkers engine in 4 KB of Python.

## Run

Set `MAKEFUN_ENV_URL` to the game environment and run `python3 main.py`.
The engine plays through the env's HTTP API (`/game`, `/move`) until the trial
ends. No model calls, no clock in the search, no unseeded randomness.
