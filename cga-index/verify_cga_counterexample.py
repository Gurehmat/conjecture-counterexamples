#!/usr/bin/env python3
"""Verify the n=12 cGA counterexample and a stronger join-family refutation."""

from __future__ import annotations

import math

from hunt_cga import cga_adjacency, cga_edges, conjectured_graph, degrees


# This labelled 12-vertex connected graph was returned by the seeded search in
# hunt_cga.py.  Vertices are 0,...,11.
COUNTEREXAMPLE_EDGES = [
    (0, 1), (0, 2), (0, 3), (0, 6), (0, 7), (0, 9),
    (1, 2), (1, 3), (1, 4), (1, 5), (1, 8), (1, 9), (1, 10), (1, 11),
    (2, 3), (2, 4), (2, 5), (2, 6), (2, 7), (2, 8), (2, 9), (2, 10), (2, 11),
    (3, 4), (3, 5), (3, 6), (3, 7), (3, 8), (3, 9), (3, 10), (3, 11),
    (4, 6), (4, 7), (4, 9),
    (5, 6), (5, 7), (5, 9),
    (6, 7), (6, 8), (6, 9), (6, 11),
    (7, 8), (7, 9), (7, 10), (7, 11),
    (8, 9), (9, 10), (9, 11),
]


def complete_bipartite_join_edges(a: int, b: int, c: int) -> list[tuple[int, int]]:
    """Build K_a join K_{b,c}, with A, B, C occupying consecutive labels."""
    if min(a, b, c) < 1:
        raise ValueError("a, b, and c must be positive")
    n = a + b + c
    A = range(0, a)
    B = range(a, a + b)
    C = range(a + b, n)
    edges = [(u, v) for u in A for v in A if u < v]
    edges += [(u, v) for u in A for v in B]
    edges += [(u, v) for u in A for v in C]
    edges += [(u, v) for u in B for v in C]
    return edges


def edge_weight(x: int, y: int) -> float:
    """One cGA contribution from an edge whose endpoint degrees are x and y."""
    small, large = sorted((x, y))
    return math.sqrt(1.0 - (small / large) ** 2)


def complete_bipartite_join_value(a: int, b: int, c: int) -> float:
    """Closed form for cGA(K_a join K_{b,c}); clique edges contribute zero."""
    n = a + b + c
    d_A, d_B, d_C = n - 1, a + c, a + b
    return (
        a * b * edge_weight(d_A, d_B)
        + a * c * edge_weight(d_A, d_C)
        + b * c * edge_weight(d_B, d_C)
    )


def best_complete_bipartite_join(n: int) -> tuple[tuple[int, int, int], float]:
    """Exhaustively optimize over positive a,b,c, breaking B/C symmetry canonically."""
    best_parameters: tuple[int, int, int] | None = None
    best_value = -1.0
    for a in range(1, n - 1):
        for b in range(1, (n - a) // 2 + 1):
            c = n - a - b
            value = complete_bipartite_join_value(a, b, c)
            if value > best_value + 1e-12:
                best_parameters, best_value = (a, b, c), value
    assert best_parameters is not None
    # Independently validate every selected maximizer using both graph-based routines.
    edges = complete_bipartite_join_edges(*best_parameters)
    # The two graph implementations add O(n^2) floating-point summands while
    # this formula groups three classes of equal summands; allow roundoff only.
    assert math.isclose(best_value, cga_edges(n, edges), rel_tol=1e-12, abs_tol=1e-9)
    assert math.isclose(best_value, cga_adjacency(n, edges), rel_tol=1e-12, abs_tol=1e-9)
    return best_parameters, best_value


def verify(label: str, edges: list[tuple[int, int]]) -> float:
    a = cga_edges(12, edges)
    b = cga_adjacency(12, edges)
    print(f"{label} edge-list implementation: {a:.15f}")
    print(f"{label} adjacency-matrix implementation: {b:.15f}")
    assert math.isclose(a, b, rel_tol=0.0, abs_tol=1e-12)
    return a


def main() -> None:
    proposed = conjectured_graph(12)
    print("counterexample degrees:", degrees(12, COUNTEREXAMPLE_EDGES))
    print("conjectured graph degrees:", degrees(12, proposed))
    counterexample_value = verify("counterexample", COUNTEREXAMPLE_EDGES)
    proposed_value = verify("conjectured graph", proposed)
    difference = counterexample_value - proposed_value
    print(f"strict improvement: {difference:.15f}")
    assert difference > 1e-10

    family_12 = complete_bipartite_join_edges(3, 3, 6)
    family_12_by_formula = complete_bipartite_join_value(3, 3, 6)
    family_12_by_edges = cga_edges(12, family_12)
    family_12_by_adjacency = cga_adjacency(12, family_12)
    assert math.isclose(family_12_by_formula, family_12_by_edges, rel_tol=0.0, abs_tol=1e-12)
    assert math.isclose(family_12_by_formula, family_12_by_adjacency, rel_tol=0.0, abs_tol=1e-12)
    assert family_12_by_formula > proposed_value + 1e-10
    print("K_3 join K_{3,6} formula implementation:", f"{family_12_by_formula:.15f}")
    print("K_3 join K_{3,6} edge-list implementation:", f"{family_12_by_edges:.15f}")
    print("K_3 join K_{3,6} adjacency-matrix implementation:", f"{family_12_by_adjacency:.15f}")

    print("\nBest K_a join K_{b,c} family member versus conjectured graph")
    print(" n | best (a,b,c) | family cGA       | conjectured cGA  | improvement")
    print("---+--------------+------------------+------------------+-----------------")
    for n in range(12, 201):
        parameters, family_value = best_complete_bipartite_join(n)
        conjectured_value = cga_edges(n, conjectured_graph(n))
        assert math.isclose(
            conjectured_value,
            cga_adjacency(n, conjectured_graph(n)),
            rel_tol=1e-12,
            abs_tol=1e-9,
        )
        improvement = family_value - conjectured_value
        assert improvement > 1e-10
        print(
            f"{n:2d} | {parameters!s:12s} | {family_value:16.12f} "
            f"| {conjectured_value:16.12f} | {improvement:.12f}"
        )
    print("PASS: K_a join K_{b,c} beats the conjectured graph for every n=12,...,200.")


if __name__ == "__main__":
    main()
