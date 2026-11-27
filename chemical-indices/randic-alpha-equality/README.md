# Randić index times independence number: the equality case of Aouchiche–Caporossi–Hansen's Conjecture 1 is false

Nov 25, 2026 (about 7:40 PM ET). Exact check plus a hand check. Nothing has been posted or submitted anywhere.

## The conjecture

M. Aouchiche, G. Caporossi, P. Hansen, "Variable neighborhood search for extremal graphs 20: Automated comparison of graph invariants", *MATCH Commun. Math. Comput. Chem.* 58 (2007) 365–384, §4.6, "Example 9 (Conjecture 1)":

> For any connected graph G with n ≥ 3 vertices, $R\cdot\alpha\le p\sqrt{pq}$. Moreover, the bound is attained if and only if G is a complete bipartite graph $K_{p,q}$ with $p=\alpha=\lceil(3n-2)/4\rceil$ and $q=\lfloor(n+2)/4\rfloor$.

$R$ is the Randić index $\sum_{uv\in E}(d_ud_v)^{-1/2}$ and $\alpha$ the independence number. The extracted PDF text lost the bracket glyphs; the reading above is the only one with $p+q=n$ under which the inequality is not already false (see below). The paper gives no proof, and no later paper we found discusses it.

## Counterexample to the "only if" (n = 12)

$p=9$, $q=3$, bound $9\sqrt{27}=27\sqrt3$.

Let $X=\{x_0,\dots,x_8\}$, $Y=\{y_0,y_1,y_2\}$, and join $x_i$ to $y_{2i\bmod 3}$ and $y_{(2i+1)\bmod3}$. Every $x$ has degree 2 and every $y$ has degree 6. The graph is connected and bipartite, has 18 edges, and is not $K_{9,3}$ (graph6 `KqCjAOgWAOD?`, file `g12.g6`).

- $R=18/\sqrt{12}=3\sqrt3$, the same as $R(K_{9,3})=27/\sqrt{27}$.
- $\alpha=9$: $X$ is independent, and $\alpha=n-\alpha'=12-3$ for a bipartite graph whose matching saturates $Y$.
- So $R\cdot\alpha=27\sqrt3=p\sqrt{pq}$: the bound is attained by a graph that is not $K_{p,q}$.

More generally, a connected bipartite graph with parts of sizes $p>q$ in which every $X$-vertex has degree $a$ and every $Y$-vertex degree $b=ap/q$ has $pa$ edges, so $R=pa/\sqrt{ab}=p\sqrt{q/p}=\sqrt{pq}$, and $\alpha=p$; it attains the bound. Another connected example: $n=16$, $p=12$, $q=4$, degrees $(3,9)$.

## The other bracket reading fails outright

With $p=\lfloor(3n-2)/4\rfloor=8$ and $q=\lceil(n+2)/4\rceil=4$ at $n=12$, the bound is $8\sqrt{32}\approx45.2548$, but $K_{9,3}$ has $R\cdot\alpha=27\sqrt3\approx46.7654$. So whichever way the brackets go, the conjecture as stated fails at $n=12$.

## What still holds

- The inequality itself (reading above): holds for all connected graphs with $n\le10$, with $K_{p,q}$ the unique extremal graph there (cached exhaustive data).
- For bipartite and König–Egerváry graphs the inequality follows from Theorem 3.1 of Liu–Nan–O–Zheng (arXiv 2607.23918, 2026), $R\le\sqrt{\alpha'(n-\alpha')}$, with $\alpha=n-\alpha'$. That theorem's equality case (proportional bipartite graphs) is exactly why the biregular graphs above tie. That paper studies a different conjecture (on $R-\alpha'$) and does not mention this one.
- So a counterexample to the inequality would have to be non-König–Egerváry. Open.

## Verification

- **Path 1:** `verify.py`: sympy exact $R$, $\alpha$ from maximum cliques of the complement, exact difference 0.
- **Path 2:** the same script finds $\alpha$ by brute force over all $2^{12}$ subsets and sums $R$ in 60-digit mpmath; difference prints as 0.
- **By hand:** above.

## Is it still open?

Checked Nov 25, 2026: read the 2007 paper's §4.6 (no proof, no status note) and arXiv 2607.23918 (does not mention it). Earlier sweep of Randić surveys found no follow-up. Not read: papers citing the 2007 paper one by one.

This is a counterexample to the equality characterization only, a weaker result than the GA = ABC one.
