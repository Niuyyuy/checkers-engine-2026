# checkers-engine-2026

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Niuyyuy/checkers-engine-2026/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Niuyyuy/checkers-engine-2026/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): the strongest checkers engine in 4,096 bytes.

## How it works

`main.py` is the whole engine, written from the board geometry up:

- **Board** — the 32 dark squares on a 64-square grid; pieces are small ints, so move generation is index arithmetic (steps ±7/±9, jumps ±14/±18).
- **Rules** — compulsory captures with free choice, multi-jumps with the same piece until it cannot jump on, crowning ends the move, no move loses. Capture generation is recursive and removes jumped pieces at once, matching the env referee.
- **Search** — negamax alpha-beta with capture quiescence (a leaf never has a forced capture), iterative deepening to a fixed 25,000-node budget per move, a transposition table that only stores values proven exact, killer moves and a history table for ordering.
- **Evaluation** — material (man 100, king 130) plus advancement terms for men, centralisation for kings, and a term that magnifies a material lead as pieces come off.
- **Protocol** — talks to the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`) and plays a lone legal move at once.

**Determinism is a hard requirement** — a contender's trials are replayed and must play the same moves. The engine therefore uses no wall clock and no randomness anywhere: every move comes from a fixed node budget, never from seconds elapsed.

## Practice results

On the kit's practice instance trial-0, run locally against the kit env and scored with the kit scorer:

| Node budget | Elo | W–D–L |
|---|---|---|
| 12,000 | 852 | 5–14–5 |
| 20,000 | 912 | 7–9–8 |
| 25,000 (trial-0) | 938 | 7–14–3 |
| 25,000 (trial-1) | 904 | 7–9–8 |

The house ladder for reference: depth-4 is 911, depth-6 is 1087, depth-8 is 1235.
