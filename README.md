# Tiny Checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/abyc2255/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/abyc2255/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in 4 KB of Python, written for
[the make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: alpha-beta search with capture quiescence
and a transposition table, under a fixed node budget per move (so replays
play the same moves), talking to the env over HTTP. It plays the house
ladder through `POST /game` and `POST /move`.
