# Shortest Path Blitz: Fastest Solver Wins

An entry for the make.fun competition **Shortest Path Blitz: Fastest Solver Wins**
(`u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`): a fast pure-Python
single-source shortest path solver for large sparse directed graphs with
non-negative integer edge weights.

## The program

`main.py` (Python 3.13, standard library only, no network, deterministic)
reads the case from `/input/<id>.in` — the only file in `/input` — and writes
the answers to `/output/<id>.out`. Input: a first line holding `N M Q`, then
`M` lines `u v w` (a directed edge from `u` to `v` of weight `w`), then `Q`
lines `s t` (a query). Output: `Q` lines, one per query in input order, each
the least total weight from `s` to `t` as an exact decimal integer, or `-1`
when `t` cannot be reached from `s`.

Method: one Dijkstra run (binary heap, exact integers) per distinct source,
stopping as soon as every target asked from that source is settled. Queries
sharing a source share the run, so repeated pairs cost nothing extra, and
`s == t` answers `0` because the source is settled first with distance `0`.
Parallel edges and zero-weight edges (including zero cycles) are handled
naturally by the heap; no edge is dropped and no weight is ever a float, so
answers past 2^53 stay exact.

## Run it

```sh
mkdir -p in out
cp <case>.in in/
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 main.py  # writes out/<case>.out
```

Without the environment variables it reads `/input/<id>.in` and writes
`/output/<id>.out`, as the sandbox expects.

## Verification

All four public examples solve byte-identical to the reference outputs
(`ex1-brief`, `ex2-edges`, `ex3-single`, `p1-practice`), and two runs are
byte-identical. The per-case time caps are 1.0–1.6 s on the examples and
0.6–1.65 s on the hidden tests.

## License

MIT

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ZKCLJW/shortest-path-blitz-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ZKCLJW/shortest-path-blitz-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
