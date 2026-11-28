# Counterexample: complementary geometric-arithmetic index

Status: **DISPROVED** at (n=12).

## Source and exact conjecture

A. M. Albalahi, J. P. Mazorodze, T. Alraqad, H. Saber, A. A. Bhatti,
A. E. Hamza, and A. Ali, “On the Minimum and Maximum Complementary
Geometric-Arithmetic Index of Connected Graphs”, *Contemporary Mathematics*
**7**(3) (2026), 3808–3819, DOI
[10.37256/cm.7320269420](https://doi.org/10.37256/cm.7320269420), p. 3815.

The paper defines

\[
cGA(G)=\sum_{uv\in E(G)}\sqrt{1-\left(\frac{\min(d(u),d(v))}
{\max(d(u),d(v))}\right)^2}.
\]

The exact statement of its Conjecture 1 is:

> “Only the graph \(K^-_{\lfloor n/2\rfloor}+\overline{K}_{n-\lfloor n/2\rfloor}\)
> maximizes \(cGA\) in the collection of connected \(n\)-order graphs
> \(\forall n\ge6\), where the graph \(K^-_{\lfloor n/2\rfloor}\) is constructed
> from the \(\lfloor n/2\rfloor\)-order complete graph
> \(K_{\lfloor n/2\rfloor}\) by removing an edge,
> \(\overline{K}_{n-\lfloor n/2\rfloor}\) represents the complement of
> \(K_{n-\lfloor n/2\rfloor}\) and ‘+’ denotes the join operation.”

Here “+” is the join, not disjoint union. I searched for a follow-up resolution
before the computation; no follow-up resolving this exact conjecture was found.

## The (n=12) counterexample

Vertices are `0, ..., 11`. The following connected simple graph has 48 edges:

```text
0-1  0-2  0-3  0-6  0-7  0-9
1-2  1-3  1-4  1-5  1-8  1-9  1-10  1-11
2-3  2-4  2-5  2-6  2-7  2-8  2-9  2-10  2-11
3-4  3-5  3-6  3-7  3-8  3-9  3-10  3-11
4-6  4-7  4-9
5-6  5-7  5-9
6-7  6-8  6-9  6-11
7-8  7-9  7-10  7-11
8-9  9-10  9-11
```

Its degree sequence in the displayed vertex order is

```text
[6, 9, 11, 11, 6, 6, 9, 10, 6, 11, 5, 6].
```

For comparison, the conjectured (n=12) graph is
\(K^-_6\vee\overline{K}_6\): use vertices `0,...,5` for (K^-_6), delete
`0-1`, use `6,...,11` for the independent set, and add every edge between
the two sets. Its degrees are

```text
[10, 10, 11, 11, 11, 11, 6, 6, 6, 6, 6, 6].
```

| Graph | Edge-list implementation | Independent adjacency-matrix implementation |
| --- | ---: | ---: |
| Counterexample | 33.530782167846326 | 33.530782167846326 |
| (K^-_6\vee\overline{K}_6) | 33.048152048606937 | 33.048152048606930 |

Thus the counterexample improves the claimed extremal value by

\[
33.530782167846326-33.048152048606937
=0.482630119239388>0.
\]

The two implementations use different representations and formula forms:
`cga_edges` implements Equation (2) over a supplied edge list, while
`cga_adjacency` rebuilds the Boolean adjacency matrix and implements
Equation (1), \(\sqrt{|d(u)^2-d(v)^2|}/\max(d(u),d(v))\).

## Stronger infinite-family evidence: \(K_a\vee K_{b,c}\)

Let \(K_{b,c}\) be the complete bipartite graph with nonempty partite sets
of sizes \(b\) and \(c\). We searched the three-parameter family

\[
F(a,b,c)=K_a\vee K_{b,c}, \qquad a,b,c\ge1.
\]

For this graph the degrees on the three parts are, respectively,
\(n-1\), \(a+c\), and \(a+b\), where \(n=a+b+c\). Hence the implementation
uses the following three edge classes (the \(K_a\) edges contribute zero):

\[
\begin{aligned}
cGA(F(a,b,c))={}&ab\,w(n-1,a+c)+ac\,w(n-1,a+b)\\
&+bc\,w(a+c,a+b),\\
w(x,y)={}&\sqrt{1-\left(\frac{\min(x,y)}{\max(x,y)}\right)^2}.
\end{aligned}
\]

This family contains every graph asserted by the conjecture. With
\(a=\lfloor n/2\rfloor\), the graph asserted by the conjecture is

\[
K^-_a\vee\overline{K}_{n-a}\cong K_{a-2}\vee K_{2,n-a}.
\]

Indeed, the two nonadjacent vertices of the deleted edge are the part of size
2, while the other \(r-2\) former clique vertices make the joined clique.

At \(n=12\), the stronger and much simpler counterexample is
\(K_3\vee K_{3,6}\). Its values are:

| Implementation | \(cGA(K_3\vee K_{3,6})\) |
| --- | ---: |
| Three-edge-class formula | 33.677571329935361 |
| Edge list | 33.677571329935382 |
| Adjacency matrix | 33.677571329935375 |

This is strictly greater than the conjectured graph’s
\(33.048152048606937\), by \(0.629419281328424\).

For every \(n=12,\ldots,200\), the verifier exhaustively tries all positive
triples with \(b\le c\) (the omitted half are isomorphic by swapping the
bipartition) and prints the resulting best triple, family value, conjectured
value, and improvement. It independently reconstructs the selected graph and
checks its formula value with both original cGA implementations. Every one of
the 189 improvements is positive. The first and last rows of the emitted
table are:

| \(n\) | best \((a,b,c)\) | family cGA | conjectured cGA | improvement |
| ---: | --- | ---: | ---: | ---: |
| 12 | (3, 3, 6) | 33.677571329935 | 33.048152048607 | 0.629419281328 |
| 13 | (3, 3, 7) | 39.961470665006 | 39.179897994424 | 0.781572670582 |
| 14 | (3, 3, 8) | 46.202702905355 | 44.710167011530 | 1.492535893825 |
| 198 | (53, 42, 103) | 9573.028426278566 | 8492.730580491238 | 1080.297845787329 |
| 199 | (53, 42, 104) | 9670.040938663391 | 8592.830532501162 | 1077.210406162229 |
| 200 | (54, 42, 104) | 9767.421732193343 | 8665.027531595217 | 1102.394200598126 |

The complete 189-row table is deliberately printed by the reproducibility
command below, rather than copied as a stale static transcript.

## Checks performed

Before searching connected graphs, the code reproduced the paper’s explicit
Theorem 1 checks at (n=6):

| Paper value | Edge-list implementation | Adjacency-matrix implementation |
| --- | ---: | ---: |
| (cGA(S_6)=\sqrt{24}) | 4.898979485566356 | 4.898979485566356 |
| (cGA(P_6)=\sqrt3) | 1.732050807568877 | 1.732050807568877 |

The dependency-free exhaustive search covered every labelled graph at orders
6 and 7 (26,704 and 1,866,256 connected graphs, respectively), agreeing
with the conjectured graph at both orders. A seeded annealed one-edge-toggle
search then examined (8\le n\le12); it first exceeded the conjectured value
at (n=12). The full run is recorded in `results.log`.

`networkx`/nauty are not installed in this environment and installing
`networkx` was blocked by the sandbox’s outbound-network policy, so the
small-order exhaustive stage is implemented directly over all labelled graph
masks. It needs no packages and is stronger than an isomorphism-reduced
enumeration for orders 6 and 7.

## Reproduce

From the repository root, run:

```powershell
python cga-index/verify_cga_counterexample.py
```

It prints both values from both implementations and ends with:

```text
PASS: K_a join K_{b,c} beats the conjectured graph for every n=12,...,200.
```

To repeat the discovery search (including the sanity checks and exhaustive
orders 6--7), run:

```powershell
python cga-index/hunt_cga.py --exhaustive-n 7 --search-through 12 --restarts 12 --steps 1200
```
