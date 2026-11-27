# Caporossi–Cvetković–Gutman–Hansen minimal-energy conjecture: held on small graphs

Checked Nov 27 2026, about 00:58–01:10 UTC. Not posted anywhere. No counterexample.

## The conjecture

Caporossi, Cvetković, Gutman, Hansen, J. Chem. Inf. Comput. Sci. 39 (1999) 984–996, as stated in Ma–Bai arXiv 1408.1283 (Conj 1.1, read through a fetch tool): among connected graphs with $n \ge 6$ vertices and $n-1 \le m \le 2(n-2)$ edges, the minimum (adjacency) energy is attained by $S_{n,m}$ (star $K_{1,n-1}$ plus $m-n+1$ edges from one leaf to other leaves) if $m \le n + \lceil (n-7)/2 \rceil$, and by $B_{n,m}$ (bipartite: two vertices on one side, one joined to all $n-2$ on the other side, the second to $m-n+2$ of them) otherwise. Ma–Bai say the bound must be read with a ceiling (with a floor it already fails at $n = 8$, $m = 9$, which our data confirm).

Proved: $m = n-1$, $2(n-2)$ (Caporossi et al.), $m = n$ (Hou), $m = n+1, n+2, n+3$ (Zhang–Kan, Li et al., Ma–Bai), bipartite graphs (Li–Zhang–Wang). Open: $n+4 \le m \le 2n-5$, which needs $n \ge 9$.

## Checks

- **Exhaustive, every connected graph on 6 to 12 vertices with $n-1 \le m \le 2(n-2)$** (`mine.cpp` on `nauty-geng -c`, compared by `cmp.py` with `ref.py`; `minima_6_12.txt`): the minimum energy always equals the conjectured graph's (ceiling reading). Open cases covered: $(9,13)$, $(10,14..15)$, $(11,15..17)$, $(12,16..19)$.
- **Annealing, $n = 13$ to 22, every $m$ from $n+4$ to $2n-5$** (`anne.cpp`, 10 restarts of 40,000 edge-swap steps, two started at $S_{n,m}$ and $B_{n,m}$; `anneal_13_22.txt`): never below the conjectured value (gap 0 to $10^{-9}$ in all 95 cases).
