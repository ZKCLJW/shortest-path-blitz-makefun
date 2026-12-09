#!/usr/bin/env python3
"""Shortest Path Blitz solver: single-source shortest paths, fastest wins.

Entry for the make.fun competition "Shortest Path Blitz: Fastest Solver Wins"
(u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

The sandbox runs this once per test case as `python3 -P -s main.py`:
it reads the case from /input/<id>.in (the only file in /input) and writes
the answers to /output/<id>.out. Standard input is closed and standard
output is not read. For local runs, MAKEFUN_INPUT_DIR and
MAKEFUN_OUTPUT_DIR override the two directories.

Input format: first line N M Q, then M lines "u v w" (directed edge u -> v
of weight w), then Q lines "s t" (query). Nodes are 0..N-1, weights are
non-negative integers up to 10^12, parallel edges and self-loops allowed.
Output format: Q lines, one per query in input order, the least total
weight from s to t as an exact decimal integer, or -1 if unreachable.

Method: one Dijkstra run (binary heap, exact integers) per distinct
source, stopping as soon as every target asked from that source is
settled. Queries sharing a source share the run; s == t answers 0
because the source is settled first with distance 0. Standard library
only; no network; deterministic.
"""

import os
import sys
from heapq import heappush, heappop

INF = 1 << 62


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    in_path = os.path.join(in_dir, names[0])
    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source: source -> list of (query_index, target).
    by_source = {}
    for i in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        group = by_source.get(s)
        if group is None:
            by_source[s] = [(i, t)]
        else:
            group.append((i, t))

    answers = [0] * q
    for s, group in by_source.items():
        # Targets still unsettled for this source, as a bytearray flag so
        # the per-pop test is a list index, not a dict lookup.
        is_target = bytearray(n)
        remaining = 0
        for _, t in group:
            if not is_target[t]:
                is_target[t] = 1
                remaining += 1
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        push = heappush
        pop = heappop
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if is_target[u]:
                remaining -= 1
                if remaining == 0:
                    break
            du = d
            for v, w in adj[u]:
                nd = du + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        for i, t in group:
            d = dist[t]
            answers[i] = -1 if d == INF else d

    out_name = os.path.splitext(names[0])[0] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(map(str, answers)))
        f.write("\n")


if __name__ == "__main__":
    main()
