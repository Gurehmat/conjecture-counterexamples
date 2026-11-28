"""Shared constructions and invariant code (implementation A: networkx) for arXiv:2610.35970."""
from fractions import Fraction
from itertools import combinations
import networkx as nx


def T_paper(n, k):
    """The paper's conjectured extremal tournament T_{n,k} (Proposition 3.3).
    Vertices a_{i,j}, 1<=i<=m=n/k, 1<=j<=k, numbered (i-1)*k+(j-1)."""
    assert n % k == 0 and n >= 3 * k
    m = n // k
    return layered([k] * m)


def layered(sizes):
    """Layered tournament: a->b iff layer(b)=layer(a)+1, or layer(b)<=layer(a)-2,
    or same layer and a<b (transitive inside a layer)."""
    lay = [i for i, s in enumerate(sizes) for _ in range(s)]
    G = nx.DiGraph()
    G.add_nodes_from(range(len(lay)))
    for a, b in combinations(range(len(lay)), 2):   # a<b so lay[a]<=lay[b]
        d = lay[b] - lay[a]
        if d == 0 or d == 1:
            G.add_edge(a, b)
        else:
            G.add_edge(b, a)
    return G


def counterexample_sizes(n, k):
    """Layer sizes (1, k, ..., k, k-1); diameter n/k (one more than T_{n,k})."""
    m = n // k
    return [1] + [k] * (m - 1) + [k - 1]


def is_tournament(G):
    return all(G.has_edge(u, v) != G.has_edge(v, u) for u, v in combinations(G.nodes, 2)) \
        and nx.number_of_selfloops(G) == 0


def avec_nx(G):
    """Average (out-)eccentricity, exact."""
    total = 0
    for v in G:
        dist = nx.single_source_shortest_path_length(G, v)
        assert len(dist) == len(G), "digraph is not strong"
        total += max(dist.values())
    return Fraction(total, len(G))


def k_connected_bruteforce(G, k):
    """Definition used in the paper: stays strong after deleting any set of < k vertices."""
    for r in range(k):
        for S in combinations(G.nodes, r):
            H = G.subgraph(set(G.nodes) - set(S))
            if not nx.is_strongly_connected(H):
                return False
    return True


def conjectured_bound(n, k):
    return Fraction(n, 2 * k) - Fraction(1, 2) + Fraction(6 * k - 3, n)
