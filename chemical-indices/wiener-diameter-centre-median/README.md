# Wiener-maximal trees of given diameter: centre and median share a vertex (Pandey–Ravi, Conjecture 3.10): holds for every tree up to 28 vertices

Nov 26 2026, about 2:22 PM ET. Not posted anywhere.

## The conjecture

D. Pandey, P. S. Ravi, *On a conjecture of DeLaViña and Waller*, arXiv 2605.24855 (May 2026).

$\mathfrak T_n(d)$ is the set of trees with $n$ vertices and diameter $d$. $C(T)$ is the centre (vertices of minimum eccentricity), $M(T)$ the median (vertices of minimum transmission $D_T(v)=\sum_u d(u,v)$), and $d(S_1,S_2)=\min\{d(x,y):x\in S_1,\,y\in S_2\}$.

- **Conjecture 3.10.** If $W(T_0)=\max\{W(T):T\in\mathfrak T_n(d)\}$, then $d(C(T_0),M(T_0))=0$, i.e. the centre and the median of every maximiser share a vertex.
- **Theorem 3.8** (proved in the paper): every vertex of a maximiser lies on a path of length $d$.
- They also determine the maximisers for $d=n-4$ (unique for $n\ge10$, $W=(n^3-25n+84)/6$; two at $n=9$) and $d=n-5$ (unique for $n\ge12$; two at $n=10$ and $n=11$).

The maximisation problem itself (Plesník 1984) is open for trees with $7\le d\le n-4$, so the conjecture is about trees nobody has described in general. The paper reports no computer check.

## Result: no counterexample

**Every tree with $n\le28$ vertices** (2,023,443,032 at $n=28$), every diameter: every maximiser of $W$ has a centre vertex that is also a median vertex. Theorem 3.8 also holds in every case.

**Extreme diameters at larger orders** (all trees with these diameters): $n=40$ with $d\le5$ or $d\ge31$; $n=50$ with $d\le5$ or $d\ge45$; $n=60$ with $d\le4$ or $d\ge56$. Same outcome.

The property is not automatic: trees that are best only within part of the enumeration (so below the true maximum) do have disjoint centre and median, for example at $n=27$, $d=18$ and $d=20$ (`results/merged_n27_n28.txt` explains the part files).

The paper's diameter $n-4$ and $n-5$ results agree with the search for every $n\le24$: the maximum $W$ at $d=n-4$ equals $(n^3-25n+84)/6$ with one maximiser for $10\le n\le24$ (two at $n=9$, $W=98$), and at $d=n-5$ there are two maximisers at $n=10$ and $n=11$ and one for $12\le n\le24$.

## Checks

- `code/pr.c`: reads `gentreeg -p` parent arrays, gets $W$ and the diameter in linear time, and for each tree that ties or beats the running maximum for its diameter computes all distances by BFS, the centre, the median, and the Theorem 3.8 test (some pair at distance $d$ with the vertex on the path between them). The tree totals match the number of unlabelled trees for every $n$ (e.g. 751,065,460 at $n=27$).
- `code/nxcheck.py`: networkx, separate code (`nx.nonisomorphic_trees`, `nx.wiener_index`, `nx.center`, `nx.barycenter`), every tree $6\le n\le16$. It gives the same maximum $W$ and the same number of maximisers for all 99 $(n,d)$ pairs, and centre meets median in every maximiser.
- What rests on one program: $17\le n\le28$ and the extreme diameters.

## Files

- `code/pr.c`, `code/pr64.c` (same, arrays for up to 64 vertices), `code/nxcheck.py`, `code/run2728.sh`
- `results/all_trees_n6_28.txt`, `results/merged_n27_n28.txt`, `results/extreme_diameters_n40_50_60.txt`, `results/networkx_check_n6_16.txt`
