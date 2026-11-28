# Counterexamples to two graph-invariant conjectures

Date: 2026-11-28. Not peer reviewed.

The search was done with help from AI coding tools (Claude Code and Codex).

## 1. Average eccentricity of k-connected tournaments ([`tournament-avec/`](tournament-avec/))

**Source:** F. J. Osaye, *Average eccentricity in k-connected tournaments*,
[arXiv:2610.35970v1](https://arxiv.org/abs/2610.35970v1) [math.CO], 2026, Conjecture 4.1:

> Let k ≥ 1 and let n be a multiple of k with n ≥ 3k. Then every k-connected tournament T of order n satisfies
> avec(T) ≤ avec(T_{n,k}) = n/(2k) − 1/2 + (6k−3)/n.

Here avec(T) is the mean over all vertices v of ecc(v) = max_u d(v,u), using directed distance.
T_{n,k} has layers 1..m (m = n/k) of k vertices each, with an arc x→y if y is in the next layer, or at least
two layers back, or in the same layer with a larger index.

**Counterexample (n = 8, k = 2):** use the same arc rules with layers {0}, {1,2}, {3,4}, {5,6}, {7}.
It is 2-connected and has **avec = 11/4**, while the conjectured maximum is **21/8**.
Arc list: [`arcs_counterexample_n8_k2.txt`](tournament-avec/arcs_counterexample_n8_k2.txt).
For k = 2 this is the paper's own Section 3 construction (used there for the diameter bound) with n = 2D.

**Family:** for every k ≥ 2 and every n = mk with m ≥ 4, layers of sizes 1, k, …, k, k−1 exceed the bound
by exactly **(m−3)/n**. A short proof is in [`RESULTS.md`](tournament-avec/RESULTS.md).

**Scope:** the k = 1 case is *not* disproved (it holds exhaustively for 3 ≤ n ≤ 10). Exhaustive search also
shows that n = 8 is the smallest order with a counterexample.

**Run the verifier** (Python 3 with `networkx`, plus Node.js on `PATH`):

```
cd tournament-avec
pip install networkx
python reproduce.py
```

It checks both graphs with two separate implementations (Python/networkx and dependency-free JavaScript)
and ends with `All assertions passed.` It rewrites the `arcs_*.txt` files.

Optional exhaustive check (needs `g++` and `gentourng` from [nauty](https://pallini.di.uniroma1.it/)):

```
g++ -O3 -o exhaustive exhaustive.cpp
gentourng 8 | ./exhaustive 8 2
```

## 2. Complementary geometric-arithmetic index ([`cga-index/`](cga-index/))

**Source:** A. M. Albalahi, J. P. Mazorodze, T. Alraqad, H. Saber, A. A. Bhatti, A. E. Hamza, and A. Ali,
*On the Minimum and Maximum Complementary Geometric-Arithmetic Index of Connected Graphs*,
Contemporary Mathematics **7**(3) (2026), 3808–3819,
[doi:10.37256/cm.7320269420](https://doi.org/10.37256/cm.7320269420), Conjecture 1.

cGA(G) = Σ over edges uv of √(1 − (min(d(u),d(v)) / max(d(u),d(v)))²).

The conjecture states that, for all n ≥ 6, only K⁻_⌊n/2⌋ ∨ (complement of K_{n−⌊n/2⌋}) maximizes cGA among
connected graphs of order n, where K⁻ is a complete graph with one edge removed and ∨ is the join.
The full quotation is in [`COUNTEREXAMPLE.md`](cga-index/COUNTEREXAMPLE.md). Please check the wording against
the published article. The publisher's abstract says the authors searched exhaustively for 5 ≤ n ≤ 10.

**Counterexample (n = 12):** **K₃ ∨ K₃,₆** has cGA ≈ **33.677571**, while the conjectured graph has
≈ **33.048152**. A second graph found by local search (≈ 33.530782) is listed edge by edge in
`COUNTEREXAMPLE.md`.

**Family K_a ∨ K_{b,c}:** it contains the conjectured graph, which is K_{⌊n/2⌋−2} ∨ K_{2,⌈n/2⌉}.
For **every n from 12 to 200**, the best member of the family beats the conjectured graph.
This is a finite computer check, not a proof for all n.

**Run the verifier** (Python 3, no third-party packages):

```
python cga-index/verify_cga_counterexample.py
```

It prints the values and the table for n = 12…200 and ends with
`PASS: K_a join K_{b,c} beats the conjectured graph for every n=12,...,200.`

To repeat the discovery search (includes exhaustive labelled-graph checks at n = 6 and 7):

```
python cga-index/hunt_cga.py --exhaustive-n 7 --search-through 12 --restarts 12 --steps 1200
```

`results.log` is the original working log; the paths in it refer to the layout used during the search.
