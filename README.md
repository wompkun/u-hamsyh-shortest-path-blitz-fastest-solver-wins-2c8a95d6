# Shortest Path Blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/wompkun/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/wompkun/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

The fastest single-source shortest path solver for large sparse directed graphs: one Dijkstra per distinct query source, stopping as soon as every target from that source is settled. Python 3.13, standard library only, exact integer distances (no floats — answers past 2^53 stay exact).

## Run it

```sh
python3 main.py
```

`main.py` reads the single case from `/input/<id>.in` and writes one answer per query, in input order, to `/output/<id>.out` (`-1` when the target is unreachable, `0` when `s == t`). Standard input is closed and standard output is not read during grading — the program only talks through those two files.

## How it is fast

- Queries are grouped by source: one Dijkstra per distinct source, never one per query (the repeated-pairs hidden test has 50,000 queries over only 25 pairs).
- Early stop: each Dijkstra ends the moment all targets asked from that source are settled.
- Cheap special cases: `M == 0` answers without any search; `s == t` is `0` without a search.
- Single-pass parse (`list(map(int, data.split()))`), `dist` as a plain int list with a large `INF`, `heapq`, and a single write (`'\n'.join(...)`).

## Tests

`tests/` holds the TDD suite (kit examples ex1/ex2/ex3 + p1-practice byte-checked against the reference outputs, and 200 small + 20 medium random graphs checked against an independent naive Dijkstra). The tests are development-only and are not part of the submitted repository.

```sh
python3 tests/run_tests.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=jk303ka9&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
