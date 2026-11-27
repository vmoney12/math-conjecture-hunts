# Mostar index with a given number of cut edges (Hosamani, arXiv 2604.06839): the main theorem is false

Nov 26 2026, about 1:41 PM ET. Not posted anywhere.

## The paper

S. M. Hosamani, *Extremal Mostar Index of Graphs with Given Number of Cut Edges*, arXiv 2604.06839 (no date shown on the page). $\mathrm{Mo}(G)=\sum_{uv\in E}|n_u-n_v|$. For a connected graph $G$ of order $n$ with exactly $k$ cut edges, $1\le k\le n-1$, it states:

- **Theorem 3.1.** $\mathrm{Mo}(G)\le k(n-2)+(n-k-1)k$, with equality iff $G$ is $K_{n-k}$ with $k$ pendant vertices at one vertex.
- **Theorem 4.1.** $\mathrm{Mo}(G)\ge\sum_{i=1}^{k}\big|\,n-2\big(\lfloor\tfrac{n-k-1}{2}\rfloor+i\big)\big|$, with equality iff $G$ is $B_{n,k}$ (or $P_n$).
- **Theorem 5.1.** With cyclomatic number $\mu$, $\mathrm{Mo}(G)\le k(n-2)+k(n-k-1)+\mu(n-3)$, "sharp".

The paper has no open problems. Its proofs of 3.1 and 4.1 lean on omitted lemmas and a "standard balancing argument". Literature check (Nov 26): no other paper on the Mostar index with given cut edges turned up.

## Theorem 3.1 is false for every $1\le k\le n-4$ in the range checked, and for all large $n$

**Smallest counterexample** ($n=5$, $k=1$): $K_4-e$ with a leaf attached to a vertex of degree 3 (graph6 `DE{`). It has one cut edge and $\mathrm{Mo}=10>6=k(n-2)+(n-k-1)k$.

**Why it fails in general.** The bound is linear in $n$ for fixed $k$, but the 2-edge-connected part can be a complete split graph. $K_a\vee bK_1$ has $\mathrm{Mo}=ab(b-1)$ (each of the $ab$ cross edges has $n_u=b$, $n_w=1$), which is cubic in $n$ for $b\approx2a$. Adding $k$ leaves at one clique vertex gives exactly $k$ cut edges and keeps the index cubic: for example $a=7$, $b=14$, $k=1$ gives $n=22$, $\mathrm{Mo}=1314$ against the bound 40; $a=10$, $b=20$, $k=5$ gives $n=35$, $\mathrm{Mo}=4110$ against 310.

**Exhaustive maxima** over all connected graphs, $5\le n\le10$ (bound in brackets):

- $n=8$: $k=1$: 52 (12), $k=2$: 46 (22), $k=3$: 42 (30), $k=4$: 40 (36); $k=5$ and $7$ meet the bound.
- $n=10$: $k=1$: 110 (16), $k=2$: 94 (30), $k=3$: 82 (42), $k=4$: 76 (52), $k=5$: 74 (60), $k=6$: 72 (66); $k=7$ and $9$ meet the bound.

The bound holds exactly when $k\ge n-3$ for every $n$ here, and fails for every $1\le k\le n-4$.

## Theorem 4.1: the inequality holds here, the equality claim is false

The stated lower bound is never violated for $5\le n\le10$, but it is attained only at $k=n-1$ (trees). For example, at $n=5$, $k=1$ the bound is 1 and the true minimum is 6 (`DT{`); at $n=10$, $k=5$ the bound is 12 and the minimum is 38. So $B_{n,k}$ does not attain it, and the bound is far from sharp.

## Theorem 5.1 is false

**Smallest counterexample** ($n=6$, $k=1$, $\mu=2$): two triangles sharing a vertex with a leaf at the shared vertex (graph6 `ECRw`, edges 0-3, 0-5, 1-4, 1-5, 3-5, 4-5, 2-5). $\mathrm{Mo}=16>14=k(n-2)+k(n-k-1)+\mu(n-3)$. Violations occur for $k\ge1$ at every $n$ from 6 to 10 (`results/exhaustive_n5_10.txt` lists the largest violating graph for each $k,\mu$).

## Checks

- `code/hos.c`: all connected graphs from nauty `geng -c`, $5\le n\le10$ (11,716,571 at $n=10$). Cut edges by deleting each edge and testing connectivity; $\mathrm{Mo}$ computed both from the $n_u,n_v$ counts and from transmissions (0 mismatches).
- `code/check.py`: networkx, separate code. Bridges by `nx.bridges`, $\mathrm{Mo}$ from the definition; same maxima and minima for $4\le n\le7$, and the split-graph family above.

## Files

- `code/hos.c`, `code/check.py`
- `results/exhaustive_n5_10.txt`, `results/networkx_check_n4_7_and_family.txt`
