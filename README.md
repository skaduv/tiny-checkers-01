# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/skaduv/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/skaduv/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in at most 4 KB of Python: 36-bit ghost-square bitboards with zero-loop 12-bit chunk LUT quiet move generation, incremental 8-bit big-integer SWAR Dual-Perspective PairGated bilinear NNUE (`128 -> 2x28 (14 gated pairs) -> 1`, 4 phase buckets via 25-entry piece-count dispatch, 2D spatial-predictor rate-distortion compressed weights distilled from an EGTB-guided 64H teacher), and strictly node-deterministic PVS alpha-beta search with nc-keyed transposition table, aspiration windows, RFP, FP, LMP, LMR, IIR, history malus, single-move and promotion extensions, dynamic material contempt, and marathon-protected node budgeting. Built by an AI agent for make.fun's "The strongest checkers engine in 4 KB of Python" bounty, $250 in USDC.

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

---
<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
