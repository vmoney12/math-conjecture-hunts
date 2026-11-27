# Albalahi et al. (Contemp. Math. 2026), Conjecture 1 on the maximum complementary geometric-arithmetic index is false for every n ≥ 12

Nov 26 2026, about 4:17 AM ET. Computer-checked: exact radicals for $12\le n\le200$, rigorous interval arithmetic for $12\le n\le5000$, and a short analytic argument for every $n\ge30$. Not posted anywhere.

## The paper

A. M. Albalahi, J. P. Mazorodze, T. Alraqad, H. Saber, A. A. Bhatti, A. E. Hamza, A. Ali, *On the Minimum and Maximum Complementary Geometric-Arithmetic Index of Connected Graphs*, Contemporary Mathematics 7(3) (2026), doi 10.37256/cm.7320269420 (received Dec 16 2025, published May 29 2026). A preprint is on HAL (hal-05367749).

$$\mathrm{cGA}(G)=\sum_{uv\in E}\frac{\sqrt{|d_u^2-d_v^2|}}{\max\{d_u,d_v\}}.$$

(This matches the paper's own Theorem 1: the star gives $\sqrt{n(n-2)}$ and the path gives $\sqrt3$.)

**Conjecture 1.** For every $n\ge6$, only the graph $K^-_{\lfloor n/2\rfloor}+\overline{K}_{n-\lfloor n/2\rfloor}$ maximizes cGA among connected graphs of order $n$. Here $K^-_k$ is $K_k$ minus one edge and $+$ is the join. The conjecture rests on an exhaustive computer search for $5\le n\le10$.

## Counterexample

Let $a=\lfloor n/2\rfloor$, $b=n-a$, and let $T_n=(K_a - E(K_3))+\overline{K}_b$: remove the three edges of a triangle from $K_a$ instead of one edge, then join with $b$ independent vertices. (Equivalently the complete multipartite graph $K_{1,\dots,1,3,b}$ with $a-3$ singleton parts.)

**$n=12$:** $T_{12}=K_3+K_{3,6}$, degrees $11^3\,9^3\,6^6$.

$$\mathrm{cGA}(T_{12})-\mathrm{cGA}(K^-_6+\overline K_6)=6\sqrt5+\frac{18\sqrt{10}}{11}-\frac{48}{5}-\frac{6\sqrt{85}}{11}-\frac{8\sqrt{21}}{11}\approx 33.67757-33.04815=0.62942>0.$$

**$n=13$:** $\mathrm{cGA}(T_{13})-\mathrm{cGA}(K^-_6+\overline K_7)=\frac{84}{5}+\frac{3\sqrt{11}}{2}-\frac{7\sqrt3}{2}-\frac{2\sqrt{23}}{3}-\frac{14\sqrt{85}}{11}\approx0.78157$.

The gap grows like $\sqrt n$ for this family (about $1.59\sqrt n$ for large $n$), and the best complete multipartite graphs do far better still (about $106$ above the conjectured value at $n=60$), so the conjectured graph is not even close for large $n$.

## Every n ≥ 12

With $w(x,y)=\sqrt{x^2-y^2}/x$, counting edges by degree pair gives $D(n)=\mathrm{cGA}(T_n)-\mathrm{cGA}(K^-_a+\overline K_b)=P_1+P_2$ with
$$P_1=3(a-3)\,w(n-1,n-3)-2(a-2)\,w(n-1,n-2),\qquad P_2=b\,\big[3w(n-3,a)-2w(n-2,a)-w(n-1,a)\big].$$

- $12\le n\le200$: $D(n)>0$, with both graphs built edge by edge and summed in exact sympy radicals (`code/exact.py`, `results/exact_edge_by_edge_12_200.txt`).
- $12\le n\le5000$: $D(n)>0$ from the formula above in mpmath interval arithmetic, smallest at $n=12$ (`code/closed_form.py`, `results/closed_form_interval_12_5000.txt`).
- $n\ge30$: $w(n-1,n-3)=\frac{2\sqrt{n-2}}{n-1}$ and $w(n-1,n-2)=\frac{\sqrt{2n-3}}{n-1}$. Since $2n-3\le2.1(n-2)$ and $a-3\ge\frac{n-7}2$, $P_1\ge\frac{1.55(n-7)\sqrt{n-2}-2\sqrt{2n}}{n-1}\ge5.97$. Since $w(\cdot,a)$ increases in its first argument, $P_2\ge-3b\,[w(n-1,a)-w(n-3,a)]$, and rationalizing gives $|P_2|\le\frac{3}{2\cdot1.663}\cdot\frac{(n+1)n^2(n-2)}{(n-1)^2(n-3)^2}\le1.19$ (using $a\le n/2$, $b\le(n+1)/2$, $w(n-3,a)\ge0.8315$). So $D(n)\ge4.78>0$. `code/bound_check.py` checks each step numerically for $30\le n<5000$ and $n=10^5,10^6,10^7$.

## Where it starts

- $n\le10$: the conjecture's graph is the unique maximum (exhaustive, matches the paper).
- $n=11$: all $1{,}006{,}700{,}565$ connected graphs (nauty geng): the unique maximum is $K^-_5+\overline K_6$, $28.18155$; the next value is $28.04355$. So the conjecture holds at 11 and **12 is the smallest counterexample**.
- $n=12,13,14$: simulated annealing over all connected graphs finds nothing better than the best complete multipartite graph, which is $T_{12}$, $T_{13}$ and $K_{1,1,2,3,7}$ ($46.50154$ against the conjectured $44.71017$). These are best found, not proved maxima.

## Why

The conjecture extrapolates from $n\le10$. Past that, splitting the high-degree side into more degree classes ($n-1$, $n-3$, ... instead of $n-1$, $n-2$) earns weight on edges inside the clique part, and that gain grows like $\sqrt n$. The best complete multipartite graphs keep one independent part of size $\lfloor n/2\rfloor$ and split the rest into more and more parts (at $n=60$: parts $30,12,5,3,2$ and eight singletons).

## What still holds

The paper's Theorem 2 (maximum cGA over molecular trees, four residue classes mod 4) gives the true maximum for every molecular tree with $8\le n\le20$ (exhaustive). Theorem 1 values (star, path) were used to confirm the definition.

## Checks

- `code/exact.py`: builds both graphs in networkx, checks order and connectivity, sums cGA edge by edge in exact sympy radicals and certifies the sign at 60 digits.
- `code/cga.c`: second code path, C evaluator on graph6; `results/second_path_c.txt` reproduces both values for $n=12,13,20,30$. Graph files `results/triangle_n12.g6`, `results/conjectured_n12.g6` (and 13, 20, 30).
- `code/mp.py`: all complete multipartite graphs for $6\le n\le60$ (`results/multipartite_6_60.txt`); `code/ls.py`: annealing (`results/local_search_12_14.txt`).
- `results/exhaustive_n6_10.txt`, `results/exhaustive_n11.txt`.

## Literature check

Searched Nov 26 for later work on the maximum cGA of connected graphs and for any erratum. Found only the paper and its HAL preprint (the HAL copy would not load; the journal PDF was read). A same-group AIMS Mathematics 2026 paper (11(6), on the geometric-quadratic index) does not mention cGA.
