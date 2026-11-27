# ABC index, Conjecture 4.1 of the 2021 review: false

Nov 25, 2026. Computer search plus a short proof. Nothing has been posted or submitted anywhere.

## The conjecture

A. Ali, K. C. Das, D. Dimitrov, B. Furtula, "Atom-bond connectivity index of graphs: a review over extremal results and bounds", *Discrete Mathematics Letters* 5 (2021) 68–93, DOI 10.47443/dml.2020.0069, Conjecture 4.1 (wording as extracted from the PDF):

> If ν and n are any integers satisfying the inequality 5 ≤ ν ≤ n − 3 then among all connected n-vertex graphs with the cyclomatic number ν, only the graph deduced from the n-vertex star S_n by adding ν edges between a fixed pendent vertex and ν other pendent vertices, has the maximum ABC index.

Here $ABC(G)=\sum_{uv\in E}\sqrt{\dfrac{d_u+d_v-2}{d_u d_v}}$, and the cyclomatic number is $\nu=m-n+1$. Call the conjectured maximizer $H_{n,\nu}$. Its degrees are: centre $n-1$; the fixed pendent vertex ("hub") $\nu+1$; the $\nu$ joined vertices $2$; the remaining $n-2-\nu$ vertices $1$.

The review poses it by extending proved theorems for $\nu=0,1,2,3,4$ (trees; unicyclic; bicyclic; Ashrafi et al. 2016 for tricyclic; tetracyclic for $n\ge7$). It excludes $\nu=n-2$ because of its Theorem 4.17, where $K^*_{2,n-2}$ (that is, $K_{2,n-2}$ plus one edge) beats $H$ for $n\ge75$.

## Counterexample

$n=10$, $\nu=7$ (16 edges). $K_{2,8}$ beats $H_{10,7}$.

- $ABC(K_{2,8})$: 16 edges of type $(2,8)$, each $\sqrt{8/16}=1/\sqrt2$. Total $8\sqrt2\approx11.31371$.
- $ABC(H_{10,7})$: centre–hub $(9,8)$ gives $\sqrt{15/72}=\sqrt{5/24}$; 7 centre–$(9,2)$ edges and 7 hub–$(8,2)$ edges give $1/\sqrt2$ each; the centre–leaf edge $(9,1)$ gives $\sqrt{8/9}=\tfrac23\sqrt2$. Total $7\sqrt2+\tfrac23\sqrt2+\sqrt{5/24}\approx11.29874$.
- Difference: $ABC(K_{2,8})-ABC(H_{10,7})=\tfrac13\sqrt2-\sqrt{5/24}$. Both terms are positive, and $(\tfrac13\sqrt2)^2=\tfrac{2}{9}=\tfrac{48}{216}>\tfrac{45}{216}=\tfrac{5}{24}$. So the difference is positive (about $0.01497$).

$K_{2,8}$ is connected, has 10 vertices and 16 edges, so cyclomatic number 7, and $5\le7\le n-3=7$. The conjecture fails.

An exhaustive search of all 211,866 connected graphs with 10 vertices and 16 edges shows $K_{2,8}$ is the unique maximizer; $H_{10,7}$ is second.

## It fails for every ν ≥ 5

Two-hub graph $T(n,\nu)$: hubs $a,b$ (not adjacent); $a$ is joined to all other $n-2$ vertices; $b$ is joined to $\nu+1$ of them. It has $n+\nu-1$ edges, so cyclomatic number $\nu$. Degrees: $a$: $n-2$, $b$: $\nu+1$, $\nu+1$ vertices of degree 2, $n-3-\nu$ leaves. For $\nu=n-3$ it is $K_{2,n-2}$.

$$ABC(T)=\sqrt2(\nu+1)+(n-3-\nu)\sqrt{\tfrac{n-3}{n-2}},\qquad ABC(H)=\sqrt2\,\nu+\sqrt{\tfrac{n+\nu-2}{(n-1)(\nu+1)}}+(n-2-\nu)\sqrt{\tfrac{n-2}{n-1}}.$$

So $D=ABC(T)-ABC(H)=\sqrt2-\sqrt{\tfrac{n-2}{n-1}}-\sqrt{\tfrac{n+\nu-2}{(n-1)(\nu+1)}}-(n-3-\nu)\Big(\sqrt{\tfrac{n-2}{n-1}}-\sqrt{\tfrac{n-3}{n-2}}\Big)$.

As $n\to\infty$ with $\nu$ fixed, $D\to\sqrt2-1-1/\sqrt{\nu+1}$, which is positive exactly when $\nu\ge5$. That matches the proved cases $\nu\le4$.

**Lower bound.** With $g(x)=\sqrt{1-1/x}$ (concave), the bracket is at most $g'(n-2)$, and $(n-3-\nu)g'(n-2)\le\frac{1}{2\sqrt{(n-2)(n-3)}}$. Hence
$$D\ \ge\ L(n,\nu)=\sqrt2-1-\sqrt{\tfrac{n+\nu-2}{(n-1)(\nu+1)}}-\tfrac{1}{2\sqrt{(n-2)(n-3)}},$$
which increases in $n$ (for fixed $\nu$) and in $\nu$ along $n=\nu+3$.

**Result.** $T(n,\nu)$ beats $H_{n,\nu}$ for every $\nu\ge5$ and every $n\ge n_0(\nu)$:

| ν | 5 | 6 | 7 | 8 | ≥ 9 |
|---|---|---|---|---|---|
| $n_0(\nu)$ | 134 | 21 | 10 | 11 | $\nu+3$ |

So for every $\nu\ge7$ the conjecture already fails at the smallest allowed order $n=\nu+3$ (where $T=K_{2,n-2}$), and for $\nu=5,6$ it fails for all large $n$.

How this was checked (`abc_proof.py`): for $5\le\nu\le30$, $D$ was evaluated in 40-digit interval arithmetic (mpmath `iv`) at every $n$ from $n_0(\nu)$ until $L(n,\nu)$ is certified positive; from there on the monotone bound covers all larger $n$. For $\nu\ge30$, $L(\nu+3,\nu)>0$ is certified at $\nu=30$, and $L$ increases in both directions. Below $n_0(\nu)$, $T$ does not beat $H$ (it may still be beaten by something else).

## Exhaustive search, all connected graphs

| n | ν checked | result |
|---|---|---|
| ≤ 9 | 5 ≤ ν ≤ n−3 | $H_{n,\nu}$ is the unique maximizer |
| 10 | 5, 6 | $H$ unique maximizer |
| 10 | 7 | $K_{2,8}$ unique maximizer (margin 0.01497) |
| 11 | 5, 6 | $H$ unique maximizer |
| 11 | 7 | $T(11,7)$ maximizer, 12.25652 vs $H$ 12.24408 |
| 11 | 8 | $K_{2,9}$ maximizer, 12.72792 vs $H$ 12.69701 |

| 12 | 5, 6 | $H$ unique maximizer |
| 12 | 7 | $T(12,7)$ maximizer, 13.21108 vs $H$ 13.19941 |
| 12 | 8 | $T(12,8)$ maximizer, 13.67661 vs $H$ 13.64704 |
| 12 | 9 | $K_{2,10}$ maximizer, $10\sqrt2\approx14.14214$ vs $H$ 14.09699 |
| 13 | 5, 6 | $H$ unique maximizer |
| 13 | 7 | $T(13,7)$ maximizer, 14.17410 vs $H$ 14.16222 |

In every failing case the maximizer is exactly the two-hub graph $T(n,\nu)$, and $H_{n,\nu}$ is second.

## Verification

- **Path 1:** `feat.c` (C, double precision) computes ABC for every graph from `nauty-geng`; maxima were picked per (n, m). The gaps between first and second place are at least 0.007, far above rounding error.
- **Path 2:** `abc_family.py` rebuilds $H_{n,\nu}$ and $T(n,\nu)$ with networkx and recomputes ABC in 50-digit interval arithmetic; the difference is certified positive at each $n_0(\nu)$. networkx also confirms the n = 10 maximizer found by search is isomorphic to $K_{2,8}$.
- **By hand:** the n = 10 case reduces to $48>45$, shown above.
- **Lean:** not done. This container has no Lean/Mathlib, and the key step is the rational comparison above.

## Is it still open?

Searched Nov 25, 2026 for later work on the maximum ABC index with given cyclomatic number or given order and size (arXiv, MATCH, Discrete Appl. Math., Discrete Math. Lett., Filomat, Open Math., Comput. Appl. Math., Google results for "Conjecture 4.1", "pentacyclic", "c-cyclic"). Papers read include Zhang–Yang–Wang–Zhang (DAM 2016), Dimitrov–Ikica–Škrekovski (Remarks), Chen–Das (DAM 2018, chromatic number), and several 2023–2026 papers on the related ABS index. None proves, disproves or restates Conjecture 4.1, and none mentions $K_{2,n-2}$ in this role.

A second check (same day) read W. Gao, MATCH 93 (2025) 549–566, on extremal $c$-cyclic graphs. Its maximum results need conditions on $f$ that ABC does not meet, and its maximizers have degrees in {2,3}, so it does not touch this conjecture. It also looked at: Ali–Dimitrov–Du–Ishfaq, DAM 257 (2019), and Tomescu, DAM (2019), which cover only $\chi_\alpha$, $\alpha>1$; Ali–Dimitrov (arXiv 1707.00733), whose lemma ABC fails; Albalahi–Dimitrov–Réti–Ali–Hussain, MATCH 92 (2024), which says outright that its theorems do not apply to ABC, ISI or AZI; Cruz–Rada–Sanchez, MATCH 88 (2022), unicyclic only; Das–Ghalavand–Ashrafi, Sombor only; and the titles of 42 papers citing the review. Nothing settles the conjecture. Not read: the paywalled 2026 *Aequationes Math.* survey on bond incident degree indices, and the full text of the 2019 DAM paper (abstract only).

## What is still open

- The true maximizer for each $(n,\nu)$ with $\nu\ge5$. Data so far: whenever the conjecture fails ($n\le13$), the maximizer is $T(n,\nu)$.
- Whether $H_{n,5}$ is the maximizer for $8\le n\le133$, and $H_{n,6}$ for $9\le n\le20$. Exhaustive search confirms it only up to $n=13$.

## Files

- `graphs.md`: the graphs (graph6, degree sequences, edge lists).
- `abc_cyc.py`: exhaustive check for $n\le10$ (needs the cached data from `feat`).
- `topabc.py`: exhaustive top-5 ABC for given $(n,m)$, streaming from `nauty-geng`.
- `abc_family.py`, `abc_proof.py`: the family and the certified inequality.
- Search code: `../code/`.
