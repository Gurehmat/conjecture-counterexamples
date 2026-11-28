# Results log: arXiv:2610.35970, Conjecture 4.1

Run date 2026-11-28.

## 2610.35970, Conjecture 4.1 (F. J. Osaye, "Average eccentricity in k-connected tournaments", v1 2026-10-26): DISPROVED

Statement (LaTeX source of v1):
> Let k >= 1 and let n be a multiple of k with n >= 3k. Then every k-connected tournament T of order n satisfies
> avec(T) <= avec(T_{n,k}) = n/(2k) - 1/2 + (6k-3)/n.

Definition used (paper, Sec. 2): k-connected = stays strong after deleting any set of fewer than k vertices.
avec = mean over v of ecc(v) = max_u d(v,u) (directed distance).

### Smallest counterexample: n=8, k=2
Layers {0},{1,2},{3,4},{5,6},{7}.  avec = 11/4 > 21/8 = avec(T_{8,2}).  Arc lists: arcs_*_n8_k2.txt

### Infinite family: every k >= 2, every n = mk with m >= 4
Layers L_0..L_m of sizes 1, k, ..., k, k-1.  Arc x->y iff layer(y)=layer(x)+1, or layer(y)<=layer(x)-2,
or same layer and x<y.  (For k=2 this is the paper's own Sec. 3 diameter-sharpness tournament.)

Eccentricities.  From L_i, forward distance to L_j (j>i) is exactly j-i, since the only forward arcs go one layer.
Layers <= i-2: distance 1.  Layer i-1: distance 2.  An earlier vertex of the same layer: distance 3 (no 2-path:
the layer is transitive, and no outside out-neighbour of x has an arc back into L_i).  Hence ecc(L_0)=m, and for
i>=1, ecc = max(m-i,2) for the first vertex of the layer and max(m-i,3) for the others.
Summing: sum ecc = k*m(m-1)/2 + m + 6k - 6.  The conjectured sum is k*m(m-1)/2 + 6k - 3.
So avec - bound = (m-3)/n > 0 for m >= 4.

k-connectivity.  Delete fewer than k vertices.  L_1..L_{m-1} (size k) stay nonempty.  At least 3 consecutive
layers survive (when m=3, losing both end layers would need k deletions).  With >=3 consecutive nonempty layers,
forward arcs, skip arcs and the detours above connect every ordered pair.

### Verification
* A: networkx (tourn.py / reproduce.py). Connectivity by deletion brute force and by max-flow.
* B: verify_b.js (Node, no libraries, own Floyd-Warshall + own connectivity), reads only the arc-list files.
* A and B agree for (n,k) = (8,2), (12,3), (16,4), for both the counterexample and T_{n,k}.
* Paper's values reproduced first: T_{n,k} formula and per-vertex eccentricities, 70/70 cases (k=1..7, m=3..12).
* Family excess (m-3)/n checked by A for k=2..8, m=3..12 (70 tournaments).
* Exhaustive (nauty 2.8.9 gentourng + exhaustive.cpp, exhaustive_output.txt):
  - (6,2) max 5/2, bound holds.  (8,2) max 11/4, 2 violators.  (10,2) max 16/5 vs 29/10, 116 violators.
  - (9,3) max 8/3, bound holds.  k=1, n=3..10: bound holds.
  So n=8 is the smallest order with a counterexample.  At (10,2) the family (31/10) is not optimal.

### Scope
* NOT disproved: the k=1 case (holds exhaustively for 3<=n<=10).  Not determined: the true maximum for general k.
* Follow-up check (2026-11-28): no refutation found.
  - arXiv: only v1, no withdrawal notice.  API queries (id; "average eccentricity" since 10-26; tournament+eccentricity;
    author Osaye since 10-01) show no paper resolving it.  Two web searches: nothing.
  - GitHub the-omega-institute/trureturing #23170 (read in full; opened 2026-10-28 by a bot account; still open):
    an automated attempt on this exact statement.  Its own verdict is "Unresolved": no proof and no counterexample.
    It reports all labeled orientations on orders 3-6, 2,400 random samples on orders 7-12, and 12 comparison
    constructions.  GitHub issue/PR, commit and code searches showed no later item that refutes it.
  - arXiv:2611.12951 (2026-11-07, by F.J. Osaye) cites the paper for its additive-constant bounds (intro, lines 94-99);
    the passages matching "tournament" do not mention Conjecture 4.1.
* Paper's own computer checks: the v1 source mentions none (no software, enumeration or numerical testing).
* Strength: elementary.  For k=2 the counterexample is exactly the paper's own Sec. 3 construction with n=2D.

### Reproduce
    cd tournament-avec
    python reproduce.py                              # needs networkx + node
    g++ -O3 -o exhaustive exhaustive.cpp             # optional, needs g++ ...
    gentourng 8 | ./exhaustive 8 2                   # ... and nauty's gentourng

