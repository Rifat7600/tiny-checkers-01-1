# Tiny Checkers — Node-Budget Search

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Rifat7600/tiny-checkers-01-1/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Rifat7600/tiny-checkers-01-1/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in at most 4,096 bytes of Python 3.13 standard library: iterative-deepening alpha-beta with a transposition table, a fixed node budget per move, quiescence through every forced capture, and a material + piece-square evaluation. It talks to the make.fun env over HTTP and plays up to 24 games a trial against the house ladder. Deterministic: fixed node budgets, no wall clock, no unseeded randomness, no model calls.
