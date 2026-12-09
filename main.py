"""Shortest Path Blitz — fastest single-source shortest path solver.

Reads one case from /input/<id>.in, writes one answer per query to
/output/<id>.out. Python 3.13, standard library only, no network, no stdin.

Design (one Dijkstra per distinct source, early stop):
  * queries are grouped by source; s == t is answered 0 without a search
  * each source runs Dijkstra once and stops as soon as every target asked
    from that source is settled
  * distances are exact ints (never floats), so answers past 2**53 stay exact
  * M == 0 is a cheap special case: only s == t is reachable
"""

import os
from heapq import heappop, heappush

# Mount points: in the Docker sandbox these are the real /input and /output;
# the process driver stands them in through env vars, so honour those first.
INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

INF = 1 << 62


def main():
    in_name = os.listdir(INPUT_DIR)[0]
    with open(os.path.join(INPUT_DIR, in_name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    answers = ["-1"] * q
    i = 3

    if m == 0:
        # No edges at all: only s == t is reachable, at distance 0.
        for k in range(q):
            if nums[i] == nums[i + 1]:
                answers[k] = "0"
            i += 2
        _write(in_name, answers)
        return

    adj = [[] for _ in range(n)]
    for _ in range(m):
        adj[nums[i]].append((nums[i + 1], nums[i + 2]))
        i += 3

    # Group queries by source; s == t is answered 0 without a search.
    by_source = {}
    for k in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            answers[k] = "0"
        elif s in by_source:
            by_source[s].append((t, k))
        else:
            by_source[s] = [(t, k)]

    hpop = heappop
    hpush = heappush
    for s, tq in by_source.items():
        targets = {t for t, _ in tq}
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        remaining = len(targets)
        while heap:
            d, u = hpop(heap)
            if d != dist[u]:
                continue
            if u in targets:
                targets.discard(u)
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    hpush(heap, (nd, v))
        for t, k in tq:
            dt = dist[t]
            if dt != INF:
                answers[k] = str(dt)

    _write(in_name, answers)


def _write(in_name, answers):
    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
    with open(os.path.join(OUTPUT_DIR, out_name), "w") as f:
        f.write("\n".join(answers))
        f.write("\n")


if __name__ == "__main__":
    main()
