"""Step 1: match the paper's own values.  Step 2: test the candidate family."""
from tourn import *

print("== Step 1: paper's T_{n,k}: computed avec vs formula n/(2k)-1/2+(6k-3)/n; per-vertex ecc claim ==")
bad = 0
cases = 0
for k in range(1, 8):
    for m in range(3, 13):
        n = m * k
        G = T_paper(n, k)
        assert is_tournament(G)
        ok = avec_nx(G) == conjectured_bound(n, k)
        for v in G:
            i, j = v // k + 1, v % k + 1
            ecc = max(nx.single_source_shortest_path_length(G, v).values())
            ok &= ecc == max(m - i, 2 if j == 1 else 3)
        cases += 1
        bad += not ok
print(f"cases={cases} mismatches={bad}")
for n, k in [(6, 2), (9, 3), (5, 1)]:
    G = T_paper(n, k)
    print(f"  T_{{{n},{k}}}: avec={avec_nx(G)}  formula={conjectured_bound(n,k)}  k-connected={k_connected_bruteforce(G,k)}")

print("\n== Step 2: layers (1,k,...,k,k-1) ==")
print(" k  m   n  tourn k-conn  conn(flow)  avec(cand)   avec(T_nk)   violates")
for k in range(2, 7):
    for m in range(3, 10):
        n = m * k
        G = layered(counterexample_sizes(n, k))
        t = is_tournament(G)
        c = k_connected_bruteforce(G, k) if k <= 4 or m <= 4 else None
        kappa = nx.node_connectivity(G)
        a = avec_nx(G)
        b = conjectured_bound(n, k)
        print(f"{k:2d} {m:2d} {n:3d}  {t!s:5} {c!s:6}  {kappa:5d}      {str(a):>9} ({float(a):.4f})  {str(b):>8} ({float(b):.4f})  {a > b}")
