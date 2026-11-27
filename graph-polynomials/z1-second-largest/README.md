# Counterexample to Andriantiana–Shozi Conjecture 1 (second-largest number of 1-nearly independent edge subsets)

**Source.** E. O. D. Andriantiana and Z. B. Shozi, *The number of 1-nearly independent edge subsets*, arXiv:2405.17154 (v1, 27 May 2024); journal version in the Iranian Journal of Mathematical Chemistry (article page ijmc.kashanu.ac.ir/article_114723.html, whose abstract still says "A conjecture on the n-vertex tree with the second-largest $Z_1$ is proposed").

**Definitions (from the paper).** $Z_1(G)$ is the number of edge subsets $S\subseteq E(G)$ containing exactly one pair of adjacent edges. $[P_{n_1},\dots,P_{n_k}]$ is the star-like tree with a centre joined to an end of each path $P_{n_i}$; it has $n_1+\dots+n_k+1$ vertices.

**Conjecture 1 (as stated).** Among all forests $F\ne P_n$ of order $n\ge 12$, $Z_1(F)\le Z_1([P_3,P_3,P_{n-7}])$, with equality iff $F=[P_3,P_3,P_{n-7}]$. The authors report a computer check for $12\le n\le 20$, and prove (Theorem 5) that $P_n$ is the maximum and (Theorem 6, Lemmas 9–10) that the second-largest is a tripod $[P_{n_1},P_{n_2},P_{n_3}]$.

## Result: false for every $n\ge 21$

Smallest counterexample, $n=21$:
$$Z_1([P_2,P_2,P_{16}])=55{,}273\;>\;Z_1([P_3,P_3,P_{14}])=55{,}247 .$$
In general, for every $n\ge21$, $Z_1([P_2,P_2,P_{n-5}])>Z_1([P_3,P_3,P_{n-7}])$. Examples: $n=22$: $94{,}056$ vs $93{,}870$; $n=25$: $457{,}170$ vs $454{,}552$; $n=30$: $6{,}155{,}865$ vs $6{,}093{,}006$.

The conjecture is true for $12\le n\le 20$ (exhaustive over trees, below), which is exactly the range the authors checked; it flips at $n=21$ ($n=20$: $32{,}434$ vs $32{,}395$).

**All $n\ge 21$.** Let $D(n)=Z_1([P_2,P_2,P_{n-5}])-Z_1([P_3,P_3,P_{n-7}])$. Exact values for $8\le n\le 399$ satisfy $D(n+4)=2D(n+3)+D(n+2)-2D(n+1)-D(n)$ (characteristic polynomial $(x^2-x-1)^2$, as expected for path legs), and
$$D(n)=(an+b)\varphi^n+(cn+d)\psi^n,\quad a=\tfrac{123\sqrt5-275}{10}\approx 0.003636,\ b=\tfrac{2005-897\sqrt5}{10}\approx-0.0753,$$
$c=-\tfrac{275+123\sqrt5}{10}$, $d=\tfrac{2005+897\sqrt5}{10}$, $\varphi=\frac{1+\sqrt5}2$, $\psi=\frac{1-\sqrt5}2$. For $n\ge21$, $an+b\ge 21a+b>0.001$ so the first term is at least $0.001\varphi^{21}>24$ and grows, while $|(cn+d)\psi^n|<1$; hence $D(n)>0$ for all $n\ge 21$ (and $D(n)<0$ for $12\le n\le20$).

**What the second-largest actually is.** Exhaustively over all trees with $n\le 25$, and over all tripods with $n\le 60$ (enough by the paper's Theorem 6), the second-largest $Z_1$ is attained uniquely by $[P_3,P_3,P_{n-7}]$ for $12\le n\le 20$ and by $[P_2,P_2,P_{n-5}]$ for $21\le n\le 60$. Disconnected forests are far below (best is $P_{n-2}\cup P_2$ or $P_{n-3}\cup P_3$; e.g. $n=21$: $40{,}568$).

## How it was checked
1. `z3.c`: exact DP over all trees from nauty `gentreeg -p` (parent arrays), weight $\prod_v y^{\binom{\deg_S v}{2}}\bmod y^2$, so $Z_0$ is the constant term and $Z_1$ the $y$ coefficient. All trees $n\le 25$ (104,636,890 at $n=25$, run in 3 chunks). Outputs `t13_22.txt`, `t23_*.txt`, `t24_*.txt`, `t25_*.txt` list the top values.
2. `brute.py`: DP matches brute force over all edge subsets on 40 random trees.
3. `indep.py`: independent formula $Z_1=\sum_v\sum_{\{u,w\}\subseteq N(v)}Z_0(T-\{u,v,w\})$ with a separate Hosoya-index routine; agrees for the key spiders at $n=20..23$.
4. `brute21.c`: brute force over all $2^{20}$ edge subsets of the 21-vertex trees: $[P_2,P_2,P_{16}]$ gives $Z_0=16{,}724$, $Z_1=55{,}273$; $[P_3,P_3,P_{14}]$ gives $Z_0=16{,}203$, $Z_1=55{,}247$; $P_{21}$ gives $Z_1=59{,}155$ (matches the paper's closed form).
5. `forest.py`, `tripod.py`, `closed.py`: forests, all tripods to $n=60$, and the closed form above.

No published refutation found (searched the web, the arXiv follow-up 2602.16272 by the same authors, which is about vertex subsets, and GitHub issues). Checked Nov 26, 2026.
