# Shortest Path Blitz Solver

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/qingwaUU/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/qingwaUU/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) on make.fun.

## What it does

A Python 3.13 program (`main.py`, standard library only) that answers
single-source shortest path queries on large sparse directed graphs with
non-negative integer edge weights. For each test case it reads
`/input/<id>.in` and writes one exact integer answer per query to
`/output/<id>.out` (`-1` when the target is unreachable).

Input format: one line `N M Q`, then `M` lines `u v w` (directed edge
`u -> v` of weight `w`), then `Q` lines `s t` (query).

## How it is fast

- **One Dijkstra per distinct source** — queries are grouped by source, so
  shared sources pay for a single search; repeated `(s, t)` pairs are
  answered from one run.
- **Early exit** — a source's search stops as soon as all of its distinct
  targets are settled.
- **Stamp arrays instead of O(N) resets** — distance/settled state is kept
  in flat lists with a per-run stamp, so a test with hundreds of sources
  never pays a full-array clear per source.
- **Exact integers only** — Python `int` throughout; path totals past 2^53
  stay exact. Zero-weight edges and self-loops are handled by plain
  Dijkstra (non-negative weights).
- **Fast I/O** — the whole input is read once and parsed with
  `map(int, data.split())`; answers are joined and written in one go.

## License

MIT — see [LICENSE](LICENSE).
