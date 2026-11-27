# Cui–Hou conjecture on the skew energy of $P_2 \square G$: false (6-vertex counterexample)

Worked out Nov 27 2026, about 00:28–00:40 UTC. Not posted anywhere.

## The conjecture

D. Cui, Y. Hou, "On the skew spectra of Cartesian products of graphs", Electron. J. Combin. 20(2) (2013) #P19, end of Section 3 (running text, no label; read through a fetch tool, PDF text only):
"We conjecture $(P_2 G^\sigma)^o$ has the maximum skew energy among all orientations of $P_2 G$ if $G^\sigma$ has the maximum skew energy among all orientations of $G$."
No hypothesis on $G$ beyond "simple and finite" (the paper's standing assumption). The Li–Lian survey (arXiv 1304.5707, Section 7.1) repeats it; that passage was seen only in a fetch tool's summary.

Definition (same paper): $(P_m G)^o$ gives copy $i$ of $G$ the orientation $\sigma$ when $i$ is odd and its converse when $i$ is even, and orients every edge between copies from copy $i$ to copy $i+1$. For $m = 2$ its skew matrix is $\begin{pmatrix} S & I \\ -I & -S \end{pmatrix}$ with $S = S(G^\sigma)$; its square is $(S^2 - I) \oplus (S^2 - I)$, so if $S$ has eigenvalues $\pm i\mu_j$ then
$$\mathcal E_S\big((P_2 G^\sigma)^o\big) = 2\sum_{j=1}^{n} \sqrt{\mu_j^2 + 1}, \qquad \mathcal E_S(G^\sigma) = \sum_{j=1}^n |\mu_j|.$$
(This formula was also checked against the explicit $2n \times 2n$ matrix in every case below.)

## Counterexample

$G = K_1 \vee (C_4 \cup K_1)$: the wheel $W_4$ (hub plus a 4-cycle) with one pendant vertex on the hub. 6 vertices, 9 edges, graph6 `EErw`.

Up to switching (which preserves the skew spectrum), $G$ has 16 orientations, with four skew spectra. The characteristic polynomials of $S^T S$ are (`exact.py`, sympy):

| $\det(xI - S^TS)$ | $\mathcal E_S(G^\sigma)$ | $\mathcal E_S((P_2G^\sigma)^o)$ |
|---|---|---|
| $(x-2)^2(x^2-7x+2)^2$ | $2\sqrt2 + 2\sqrt{7+2\sqrt2} \approx 9.098492$ (**maximum**, 8 of the 16 classes) | $4\sqrt3 + 4\sqrt{9+2\sqrt{10}} \approx 22.586839$ |
| $x^2(x-4)^2(x-5)^2$ | $4 + 2\sqrt5 \approx 8.472136$ (2 classes) | $4 + 4\sqrt5 + 4\sqrt6 \approx 22.742231$ |
| $x^2(x^2-9x+12)^2$ | $2\sqrt{9+4\sqrt3} \approx 7.982031$ | $\approx 22.058054$ |
| $x^2(x^2-9x+4)^2$ | $2\sqrt{13} \approx 7.211103$ | $\approx 21.196890$ |

So every maximum-skew-energy orientation $\sigma$ of $G$ gives $\mathcal E_S((P_2G^\sigma)^o) = 4\sqrt3 + 4\sqrt{9+2\sqrt{10}}$, while an orientation $\tau$ with smaller $\mathcal E_S(G^\tau)$ gives the larger $4(1+\sqrt5+\sqrt6)$. The difference is $4\big(1+\sqrt5+\sqrt6-\sqrt3-\sqrt{9+2\sqrt{10}}\big) = 0.155391531\ldots$ (interval arithmetic: $1+\sqrt5+\sqrt6 - \sqrt3 - \sqrt{9+2\sqrt{10}} \in [0.0388478828, 0.0388478829]$).

Exhaustive check of all $2^{13} = 8192$ switching classes of orientations of $P_2 \square G$ (12 vertices, 24 edges; `fullp2.py`): the maximum skew energy is $22.742230881\ldots = 4(1+\sqrt5+\sqrt6)$, reached by exactly 2 classes (the $(P_2G^\tau)^o$ ones); the conjectured orientation gives the second-largest value. Output in `ex6.txt`.

## How common, and a bipartite counterexample

`cuihou1.py n` compares, for every connected graph on $n$ vertices with a cycle, $\min_{\sigma \text{ max}} \mathcal E_S((P_2G^\sigma)^o)$ with $\max_\tau \mathcal E_S((P_2G^\tau)^o)$ (a positive gap is a counterexample). Results (`step1_all.txt`):
- $n \le 5$: none.
- $n = 6$: exactly one graph, the one above (so it is the smallest counterexample of this kind).
- $n = 7$: 5 of 842 graphs (largest gap 0.1335, `F?rew`).

Since Cui–Hou proved the conjecture for trees (Corollary 3.11) and the maximal orientations there make every even cycle oddly oriented, bipartite graphs were scanned separately (`cuihou1b.py`, `step1_bip.txt`): none on 6 or 7 vertices; 4 of 159 on 8 vertices; 12 of 683 on 9 vertices. The smallest is $G$ = $K_{3,3}$ minus an edge $uv$, with a pendant vertex at $u$ and at $v$ (graph6 ``G?`vF?``, 8 vertices, 10 edges). There (`exact8.py`, `ex8.txt`): the maximum-energy orientations have $\det(xI - S^TS) = (x-1)^2(x^3-9x^2+20x-4)^2$, $\mathcal E_S = 11.254426\ldots$ and $\mathcal E_S((P_2G^\sigma)^o) = 28.551547\ldots$, while an orientation with $\det(xI - S^TS) = x^2(x-4)^2(x-3)^4$ ($\mathcal E_S = 4 + 4\sqrt3$) gives $20 + 4\sqrt5 = 28.944272\ldots$; exhaustive over all 8192 classes of $P_2 \square G$, $20 + 4\sqrt5$ is the maximum (one class).

## Why it fails (a remark, not needed for the disproof)

$\sum_j \mu_j^2 = 2m$ for every orientation, but $\sqrt{\mu^2+1}$ rewards a zero eigenvalue with 1 where $|\mu|$ gives 0, so an orientation with larger skew nullity and an otherwise flat spectrum can win on $P_2 \square G$ while losing on $G$.

## Files

`cuihou1.py`, `cuihou1b.py` (scans), `detail.py` (all orientations of one graph, with the explicit $P_2$ matrix), `fullp2.py` (all orientations of $P_2 \square G$), `exact.py`, `exact8.py` (sympy characteristic polynomials), outputs `step1_all.txt`, `step1_bip.txt`, `ex6.txt`, `ex8.txt`.

## Literature check

Read (fetch tool, text only): the Cui–Hou paper itself; Chen–Li–Lian arXiv 1305.3414 (proves a different Cui–Hou conjecture, 2.9, and generalises their product construction for regular graphs); Li–Lian arXiv 1305.7305 (products, regular case only); Guo–Wang–Xiao arXiv 1603.04280 (5-regular, partly read); the Li–Lian survey 1304.5707 (Section 7 only in summary). None mentions a counterexample or a resolution. The proved cases (trees; $k$-regular $G^\sigma$ with $S^TS = kI$) are consistent with this, since both counterexamples are irregular with cycles. The search was not exhaustive.
