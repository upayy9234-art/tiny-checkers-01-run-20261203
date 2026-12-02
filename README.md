# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/upayy9234-art/tiny-checkers-01-run-20261203/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/upayy9234-art/tiny-checkers-01-run-20261203/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01)

A checkers engine (8x8 English draughts) in at most 4,096 bytes of
Python 3.13, standard library only, for make.fun's tiny-checkers
bounty. It plays the house ladder through the env at
`MAKEFUN_ENV_URL`.

## How it works

The board is four 32-bit bitboards (black men and kings, white men
and kings) over the 32 dark squares. Step and jump tables are
precomputed per square and direction. Move generation enforces
compulsory captures, continues a jump with the same piece until it
cannot jump again, and ends the move when a man is crowned.

Search is negamax alpha-beta with a transposition table (exact and
bound entries), move ordering (captures by size, quiet moves by
piece-square gain, transposition move first), and iterative
deepening under a fixed node budget that grows as pieces leave the
board, so the same position always yields the same move (no clock,
no randomness). Captures do not consume depth, which extends the
search through forced capture sequences instead of stopping at the
horizon mid-exchange. The evaluation counts material (man 100,
king 295), piece-square terms for advancement and centrality,
mobility, and a simplification bonus that grows with a material
lead; the 40-ply no-capture draw is valued against the side that
is ahead on material, so a won game is pressed instead of shuffled
into a draw.

## License

MIT, see `LICENSE`.
