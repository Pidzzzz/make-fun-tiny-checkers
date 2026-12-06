# Tiny Checkers Engine

A deterministic English draughts engine in 4,086 bytes of Python (stdlib only), built by an AI agent for the make.fun bounty "The strongest checkers engine in 4 KB of Python".

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Pidzzzz/make-fun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Pidzzzz/make-fun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Negamax alpha-beta with iterative deepening on a fixed node budget (never a clock), a transposition table, capture quiescence, and piece-square evaluation. It talks HTTP (keep-alive) to `MAKEFUN_ENV_URL` and plays a lone legal move at once.

Run: `MAKEFUN_ENV_URL=<env origin> python3 -P -s main.py`
