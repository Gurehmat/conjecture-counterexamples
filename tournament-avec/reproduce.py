"""One-command reproduction of the counterexample to Conjecture (arXiv:2610.35970).
   py -3.14 reproduce.py          (needs networkx; also needs `node` on PATH for implementation B)
Writes arcs_*.txt, evaluates each with implementation A (networkx) and B (verify_b.js) and asserts agreement."""
import os
import re
import subprocess
from fractions import Fraction

from tourn import *

HERE = os.path.dirname(os.path.abspath(__file__))


def run(n, k):
    out = []
    for tag, G in [("counterexample", layered(counterexample_sizes(n, k))), ("conjectured_extremal_T", T_paper(n, k))]:
        arcs = sorted(G.edges)
        path = os.path.join(HERE, f"arcs_{tag}_n{n}_k{k}.txt")
        with open(path, "w") as f:
            f.write(f"# {tag} n={n} k={k}; each line 'u v' is the arc u->v\n")
            f.writelines(f"{u} {v}\n" for u, v in arcs)

        a = avec_nx(G)
        assert is_tournament(G)
        assert k_connected_bruteforce(G, k) and nx.node_connectivity(G) == k
        eccs = [max(nx.single_source_shortest_path_length(G, v).values()) for v in range(n)]
        print(f"\n{tag}  n={n} k={k}")
        print(f"  arcs ({len(arcs)}): " + " ".join(f"{u}>{v}" for u, v in arcs))
        print(f"[A] tournament=True {k}-connected=True (deletion brute force; flow connectivity={nx.node_connectivity(G)}) "
              f"ecc={eccs} avec={a} = {float(a):.6f}")

        b = subprocess.run(["node", os.path.join(HERE, "verify_b.js"), str(k), path],
                           capture_output=True, text=True, check=True).stdout.strip()
        print(b.replace(HERE + os.sep, ""))
        p, q = re.search(r"avec=(\d+)/(\d+)", b).groups()
        assert Fraction(int(p), int(q)) == a, "implementations disagree"
        assert "tournament=true" in b and f"{k}-connected=true" in b
        out.append(a)
    cex, ext = out
    bound = conjectured_bound(n, k)
    assert ext == bound and cex > bound
    print(f"  => conjectured maximum {bound}, counterexample {cex}: VIOLATED by {cex - bound}")


for n, k in [(8, 2), (12, 3), (16, 4)]:
    run(n, k)
print("\nFamily check: layers (1,k,..,k,k-1) exceed the bound by exactly (m-3)/n, m=n/k")
count = 0
for k in range(2, 9):
    for m in range(3, 13):
        n = m * k
        G = layered(counterexample_sizes(n, k))
        assert is_tournament(G) and nx.node_connectivity(G) == k
        assert avec_nx(G) - conjectured_bound(n, k) == Fraction(m - 3, n)
        count += 1
print(f"  verified for k=2..8, m=3..12 ({count} tournaments)")

print("\nAll assertions passed.")
