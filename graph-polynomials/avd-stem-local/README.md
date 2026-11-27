# Chen–He–Lai–Li, arXiv 2610.11446, Conjecture 6.1 (local average order of dominating sets at a stem)

$\operatorname{avd}_v(G)$ = average size of the dominating sets that contain $v$. Conjecture: if $G$ has $n\ge2$ vertices, no isolated vertices, and $v$ is adjacent to $l\ge1$ leaves, then $\operatorname{avd}_v(G)\le\frac{4n+1}6$, with equality iff $l=1$ and $G$ is star-like (every vertex a leaf or adjacent to one or two leaves). Open case left by the paper: $l=1$ and $v$ has a neighbour that is neither a leaf nor a stem.

## Result: holds for every graph up to 11 vertices
- Connected graphs suffice: for $G=H\cup K$ with $v\in H$, $\operatorname{avd}_v(G)=\operatorname{avd}_v(H)+\operatorname{avd}(K)$ and $\operatorname{avd}(K)\le 2|K|/3$ (Beaton–Cameron).
- `avds.c`: every stem of every connected graph, exact integer comparison, plus a check that each equality case is $l=1$ and star-like.
- $n=11$: all 1,006,700,565 connected graphs (OEIS A001349), 111,398,914 stems, 0 violations, 243 equalities, all of the stated kind. $n\le10$ likewise.
- In the open case the largest value found is exactly $\frac{4n+1}6-\frac16=\frac{2n}3$ for every $5\le n\le11$, so the open case seems to satisfy the sharper bound $2n/3$.

## Equivalent form
Attaching a leaf $w$ at $v$ multiplies the local polynomial by $1+x$: $D_v(G,x)=(1+x)D_v(G-w,x)$, so $\operatorname{avd}_v(G)=\operatorname{avd}_v(G-w)+\tfrac12$. Hence, for $n\ge3$, the conjecture is equivalent to: every graph $H$ on $m$ vertices without isolated vertices has $\operatorname{avd}_v(H)\le\frac{2m+1}3$ at every vertex $v$. `avdall.c` checks that for all connected $H$ with $m\le10$ (no violations).

No counterexample. Not relayed.
