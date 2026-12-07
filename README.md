# Tiny checkers engine

A deterministic alpha-beta checkers engine in 4 KB of Python for make.fun's
tiny-checkers-01-run-20261201 bounty. It plays through the env at
MAKEFUN_ENV_URL with a fixed node budget (no clock, no randomness).

## Design

Negamax alpha-beta with a transposition table and capture-only quiescence,
driven by iterative deepening that stops on a fixed 20,000-node budget per
move — never a clock — so replays reproduce the moves byte-for-byte.
Material + piece-square evaluation (man 100, king 140). Compulsory captures
with multi-jump continuation; crowning ends the move.

## Local grade

Mean Elo ~1078 over 4 practice trials (24 games each) against the house
ladder — about house depth-6 level (1087), above depth-4 (911). Deterministic:
identical moves over repeated runs. Clock use ~40% of the 360 s trial budget.
