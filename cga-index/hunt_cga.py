#!/usr/bin/env python3
"""Reproducible search for Albalahi et al.'s cGA conjecture.

No third-party packages are required.  `cga_edges` and `cga_adjacency`
are deliberately independent implementations of the index.
"""

from __future__ import annotations

import argparse
import itertools
import math
import random
from dataclasses import dataclass


def all_pairs(n: int) -> list[tuple[int, int]]:
    return [(i, j) for i in range(n) for j in range(i + 1, n)]


def degrees(n: int, edges: list[tuple[int, int]]) -> list[int]:
    result = [0] * n
    for u, v in edges:
        result[u] += 1
        result[v] += 1
    return result


def cga_edges(n: int, edges: list[tuple[int, int]]) -> float:
    """Definition (2), accumulating once per supplied edge."""
    d = degrees(n, edges)
    total = 0.0
    for u, v in edges:
        small, large = sorted((d[u], d[v]))
        total += math.sqrt(1.0 - (small / large) ** 2)
    return total


def cga_adjacency(n: int, edges: list[tuple[int, int]]) -> float:
    """Definition (1), rebuilt from a Boolean adjacency matrix."""
    a = [[False] * n for _ in range(n)]
    d = [0] * n
    for u, v in edges:
        a[u][v] = a[v][u] = True
        d[u] += 1
        d[v] += 1
    total = 0.0
    for u in range(n):
        for v in range(u + 1, n):
            if a[u][v]:
                total += math.sqrt(abs(d[u] * d[u] - d[v] * d[v])) / max(d[u], d[v])
    return total


def checked_value(n: int, edges: list[tuple[int, int]]) -> float:
    x = cga_edges(n, edges)
    y = cga_adjacency(n, edges)
    if not math.isclose(x, y, rel_tol=0.0, abs_tol=1e-12):
        raise AssertionError(f"independent cGA implementations disagree: {x!r} != {y!r}")
    return x


def connected(n: int, edges: list[tuple[int, int]]) -> bool:
    if not edges:
        return n <= 1
    neighbours = [set() for _ in range(n)]
    for u, v in edges:
        neighbours[u].add(v)
        neighbours[v].add(u)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in neighbours[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == n


def conjectured_graph(n: int) -> list[tuple[int, int]]:
    """K^-_{floor(n/2)} join complement(K_{n-floor(n/2)})."""
    a = n // 2
    assert a >= 3
    edges = []
    for u in range(a):
        for v in range(u + 1, a):
            if (u, v) != (0, 1):  # the deleted K_a edge
                edges.append((u, v))
    for u in range(a):
        for v in range(a, n):
            edges.append((u, v))
    return edges


def complete_split_graph(n: int, a: int) -> list[tuple[int, int]]:
    """K_a join complement(K_{n-a}), useful competing family."""
    edges = [(u, v) for u in range(a) for v in range(u + 1, a)]
    edges += [(u, v) for u in range(a) for v in range(a, n)]
    return edges


def exhaustive_labeled(n: int) -> tuple[float, list[tuple[int, int]], int]:
    """Enumerate every labelled simple graph and retain connected maximizers."""
    pairs = all_pairs(n)
    best = -1.0
    best_edges: list[tuple[int, int]] = []
    checked = 0
    for mask in range(1 << len(pairs)):
        edges = [pair for bit, pair in enumerate(pairs) if mask & (1 << bit)]
        if not connected(n, edges):
            continue
        checked += 1
        value = cga_edges(n, edges)
        if value > best + 1e-12:
            best, best_edges = value, edges
    # Verify the winner by the independent implementation only after the exhaustive pass.
    if not math.isclose(best, cga_adjacency(n, best_edges), abs_tol=1e-12):
        raise AssertionError("exhaustive winner failed independent verification")
    return best, best_edges, checked


def random_connected_graph(n: int, p: float, rng: random.Random) -> list[tuple[int, int]]:
    # A random tree makes connectivity unconditional; add each remaining edge independently.
    chosen = {tuple(sorted((v, rng.randrange(v)))) for v in range(1, n)}
    for u, v in all_pairs(n):
        if (u, v) not in chosen and rng.random() < p:
            chosen.add((u, v))
    return sorted(chosen)


def local_search(n: int, restarts: int, steps: int, seed: int) -> tuple[float, list[tuple[int, int]]]:
    """Annealed one-edge toggle search; every accepted state is connected."""
    rng = random.Random(seed)
    pairs = all_pairs(n)
    global_best = checked_value(n, conjectured_graph(n))
    global_edges = conjectured_graph(n)
    for restart in range(restarts):
        edges = random_connected_graph(n, 0.45, rng)
        value = cga_edges(n, edges)
        for step in range(steps):
            u, v = pairs[rng.randrange(len(pairs))]
            candidate = list(edges)
            edge = (u, v)
            if edge in candidate:
                candidate.remove(edge)
            else:
                candidate.append(edge)
                candidate.sort()
            if not connected(n, candidate):
                continue
            candidate_value = cga_edges(n, candidate)
            temperature = 0.15 * (1.0 - step / steps) + 0.002
            if candidate_value >= value or rng.random() < math.exp((candidate_value - value) / temperature):
                edges, value = candidate, candidate_value
            if value > global_best + 1e-12:
                global_best, global_edges = value, list(edges)
    checked_value(n, global_edges)
    return global_best, global_edges


def format_edges(edges: list[tuple[int, int]]) -> str:
    return " ".join(f"{u}-{v}" for u, v in edges)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--exhaustive-n", type=int, default=7)
    parser.add_argument("--search-through", type=int, default=40)
    parser.add_argument("--restarts", type=int, default=30)
    parser.add_argument("--steps", type=int, default=3000)
    parser.add_argument("--seed", type=int, default=20261128)
    args = parser.parse_args()

    # Paper sanity checks: Theorem 1 gives cGA(S_n)=sqrt(n(n-2)) and cGA(P_n)=sqrt(3).
    star6 = [(0, v) for v in range(1, 6)]
    path6 = [(v, v + 1) for v in range(5)]
    for name, graph, expected in (
        ("star S6", star6, math.sqrt(24)),
        ("path P6", path6, math.sqrt(3)),
    ):
        by_edges = cga_edges(6, graph)
        by_adjacency = cga_adjacency(6, graph)
        assert math.isclose(by_edges, by_adjacency, rel_tol=0.0, abs_tol=1e-12)
        assert math.isclose(by_edges, expected, rel_tol=0.0, abs_tol=1e-12)
        print(
            f"SANITY {name} edge-list={by_edges:.15f} "
            f"adjacency={by_adjacency:.15f} expected={expected:.15f}"
        )

    for n in range(6, args.exhaustive_n + 1):
        best, edges, count = exhaustive_labeled(n)
        candidate = conjectured_graph(n)
        print(f"EXHAUSTIVE n={n} connected-labelled={count} best={best:.15f}")
        print("  best_edges", format_edges(edges))
        print(f"  conjectured={checked_value(n, candidate):.15f}")

    for n in range(max(8, args.exhaustive_n + 1), args.search_through + 1):
        candidate = conjectured_graph(n)
        candidate_value = checked_value(n, candidate)
        best, edges = local_search(n, args.restarts, args.steps, args.seed + n)
        print(f"LOCAL n={n} conjectured={candidate_value:.15f} best={best:.15f}")
        if best > candidate_value + 1e-10:
            print("COUNTEREXAMPLE", n, format_edges(edges))
            return
    print("NO COUNTEREXAMPLE FOUND")


if __name__ == "__main__":
    main()
