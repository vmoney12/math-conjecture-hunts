# Maximum SDD and maximum inverse degree over k-cyclic graphs have the same extremal graph for 6 ≤ k ≤ 40, with explicit orders (Albalahi–Ali conjecture; already claimed proved for all k)

Nov 25, 2026 (about 9:20 PM ET). A proof for bounded k, computer-assisted. Not a counterexample. Nothing has been posted or submitted anywhere.

**Status: already claimed proved** for every $k\ge3$ and large $n$ by Petojević, Orlić and Palacios (Mathematics 14(18) (2026) 3364), with no explicit threshold. What this writeup adds: an independent proof for $6\le k\le40$, exact thresholds for $k\le15$, and explicit (loose) thresholds up to $k=40$. See the last section.

## The conjecture

$ID(G)={}^0R_{-1}(G)=\sum_v 1/d_v$ and $SDD(G)=\sum_{uv\in E}\big(d_u/d_v+d_v/d_u\big)$. A connected graph is $k$-cyclic when $m=n+k-1$.

Albalahi and Ali, J. Math. 2022, Art. 7783128, restated as Conjecture 2 in the SDD survey, MATCH 90 (2023) 263–299:

> In the class of all k-cyclic connected graphs of a given order n, the sets of extremal graphs with respect to the indices ${}^0R_{-1}$ and SDD are the same for k ≥ 6 provided that n is sufficiently large.

Extremal means maximal. (Quoted from the survey.)

## Notation

For a graph $H$ with $k$ edges and no isolated vertices, put
$$\mathrm{cost}(H)=\sum_{v\in H}\frac{d_H(v)}{d_H(v)+1},\qquad c(k)=\min_{|E(H)|=k}\mathrm{cost}(H).$$
The *hub graph* of $H$ on $n$ vertices is $K_1\vee\big(H\cup(n-1-|V(H)|)K_1\big)$. It is connected and $k$-cyclic.

## Result

For every $k$ with $6\le k\le40$:

1. **The cost minimiser $H^*_k$ is unique** (it is a threshold graph; its degrees are listed in `results/gap_*.txt`, e.g. $H^*_6=K_4$, $H^*_{15}=K_6$, $H^*_{16}$ = threshold set $\{6,4,3,2,1\}$).
2. **Inverse degree.** For every $n\ge|V(H^*_k)|+1$, the unique connected $k$-cyclic graph of order $n$ with maximum $ID$ is the hub graph of $H^*_k$. This part is proved here without outside lemmas.
3. **SDD.** Assume the lemma that every SDD-maximal connected $k$-cyclic graph of order $n$ has a vertex of degree $n-1$ (arXiv 2609.10561, a 2026 corrigendum; not re-proved here). Then for every $n\ge N(k)$ the unique SDD maximiser is the same hub graph. $N(k)$ is explicit (`results/n0bound.txt`). For $6\le k\le15$ the exact threshold, from a full enumeration of the hub class, is

| k | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|
| hub-class SDD agrees with ID from n = | 14 | 19 | 20 | 21 | 21 | 25 | 26 | 27 | 28 | 28 |

   Just below each threshold the SDD winner is the hub graph of the star $K_{1,k}$ (at $k=9$, $n=20$ the two tie exactly). So "sufficiently large" is needed.

So, given that lemma, the conjecture holds for $6\le k\le40$.

## Proof of 2 (inverse degree)

Maximising $ID$ is minimising $C(G)=\sum_v(1-1/d_v)=n-ID(G)$. For the hub graph of $H^*$, $C=1-\frac1{n-1}+c(k)=:B(n)$ (hub vertex $1-\frac1{n-1}$; a vertex of $H$ gets $1-\frac1{d_H+1}=\frac{d_H}{d_H+1}$; pendant vertices give 0). Claim: $C(G)\ge B(n)$ for every connected $k$-cyclic $G$ of order $n$, with equality only for the hub graph of $H^*$.

*Induction step (a pendant vertex).* Let $p$ be pendant with neighbour of degree $t\le n-1$, and $G'=G-p$ (connected, $k$-cyclic, order $n-1$). Then
$$C(G)=C(G')+\frac1{t(t-1)}\ \ge\ B(n-1)+\frac1{(n-1)(n-2)}=B(n).$$
Equality needs $t=n-1$ and $G'$ extremal. Then $G'$ is the hub graph of $H^*$, and $p$ hangs on a vertex of degree $n-2$ in $G'$. That is the hub (giving the hub graph of $H^*$ on $n$ vertices), or a vertex of $H^*$ adjacent to everything in $G'$, in which case $H^*=K_1\vee(H^*-w)$ and $G$ is again isomorphic to the hub graph of $H^*$.

*Base ($\delta\ge2$).* Each term is $\ge\frac12$, so $C\ge n/2$, which beats $B(n)<1+c(k)$ once $n\ge2+2c(k)$. For smaller $n$, `code/base.py` computes the exact minimum $L(n,m)$ of $\sum(1-1/d_i)$ over integers $2\le d_i\le n-1$ with $\sum d_i=2m$ (by concavity an extreme point: as many $n-1$'s and 2's as possible, one value between). When $L(n,m)>B(n)$ there is nothing to do. The remaining 50 cases $(k,n,m)$ are enumerated with `nauty-geng -c -d2`. In every case no graph has $C<B(n)$, and when some graph has $C=B(n)$ it is exactly one graph, the hub graph of $H^*$ (checked by isomorphism). Arithmetic is exact (`code/cfilt.c` compares integers $\sum_v L/d_v$, $L=\mathrm{lcm}(1,\dots,n-1)$, against the rational bound). Largest case: $n=12$, $m=48$, 19.5 million graphs. Results: `results/base_6_15.txt`, `results/base_16_40.txt`. $\blacksquare$

## Proof of 3 (SDD, given the lemma)

With a vertex of degree $n-1$, $G$ is the hub graph of some $H$ with $k$ edges, and
$$SDD(G)=(n-1)\big(n-1-\mathrm{cost}(H)\big)+1+\frac{2k}{n-1}+E(H),\qquad E(H)=\sum_{uv\in E(H)}\Big(\frac{d_u+1}{d_v+1}+\frac{d_v+1}{d_u+1}\Big).$$
So $SDD(H^*)-SDD(H)=(n-1)\big(\mathrm{cost}(H)-c(k)\big)-\big(E(H)-E(H^*)\big)$.

- *Cost gap.* `code/gap.c` enumerates every graphical degree sequence with sum $2k$ (Erdős–Gallai; 5.8 million at $k=40$) and finds the smallest and second-smallest cost. The minimum is unique and is the threshold sequence of $H^*$, which has a unique realisation, so every $H\ne H^*$ has $\mathrm{cost}(H)-c(k)\ge\delta_k>0$ (smallest: $\delta_{33}=1/504$).
- *Bound on E.* Adjacent vertices of $H$ cover at most $k$ edges, so $(d_u+1)+(d_v+1)\le k+3$ with both $\ge2$. Each edge term is at most $\frac{k+1}2+\frac2{k+1}$, so $E(H)\le E(K_{1,k})$.
- Hence $H^*$ wins for $n-1>\big(E(K_{1,k})-E(H^*)\big)/\delta_k$. That defines $N(k)$ (`code/n0bound.py`, exact rationals). The bounds are loose (e.g. $N(33)=249{,}935$), but finite. For $k\le15$, `code/hub.c` + `code/n0.py` list every $H$ with $k$ edges and give the exact thresholds in the table. $\blacksquare$

## Checks

- `code/thr.py`, `code/uniq.py`: among threshold graphs the cost minimiser is unique for every $k\le90$ (shape $\{t,\dots,1\}\setminus\{j\}$).
- `code/ex.c`: exhaustive over all connected $k$-cyclic graphs, $n\le10$ ($6\le k\le12$) and $n=11$ ($k\le8$), `results/ex_*.txt`. The ID maximiser is always the hub graph of $H^*$, matching part 2. The SDD maximiser differs at these small $n$, as the thresholds predict.
- `results/n0_6_15.txt`: direct comparison over the hub class for 60 consecutive orders past each threshold. (At $k=9$ the script's float rounding reports the exact tie at $n=20$; the true threshold is 21.)

## Limits

- Part 3 rests on the lemma from arXiv 2609.10561, which was not re-proved here.
- Only $6\le k\le40$. The method extends while the base enumeration stays feasible (order $\approx\sqrt{2k}+3$).

## Is it still open?

Checked Nov 25, 2026 (pages read through a summarizing fetch tool; check quotes against the PDFs):

- **The maximum version is claimed proved.** Petojević, Orlić, Palacios, "Triangular Root: A Solution to Three Conjectures and a Bridge Between c-Cyclic Graphs and Ramanujan τ Numbers", *Mathematics* 14(18) (2026) 3364 (16 Sep 2026). Abstract: "for sufficiently large n both indices are simultaneously maximized by the same optimal degree sequence, determined by the triangular root", confirmed "for all c ≥ 3". Their $H^*$ is a clique $K_t$ plus one vertex of degree $r=k-\binom t2$, $t=\lceil(\sqrt{8k+1}-1)/2\rceil$, the same graph as here. Their threshold $n_{glob}(c)$ is shown to exist but not given. They rely on Albalahi–Ali's Proposition 1 without citing the corrigendum. They also note the conjecture's sets differ at small $n$ (e.g. $k=6$, $n=8$) and that a "minimum" reading is false.
- **The lemma** used in part 3 is Proposition 1 of Albalahi–Ali (J. Math. 2022), whose proof had a gap fixed in arXiv 2609.10561 (Albalahi, Ali): "If a graph G possesses the largest SDD index among all k-cyclic graphs of order n, then the maximum degree of G is n-1, where $0 \le k \le n-2$."
- **The inverse-degree part** is essentially Hu, Li, Shi, Xu, DAM 155 (2007) 1044–1054, Thm 3.5 (maximum ${}^0R_\alpha$, $\alpha\le-1$, for given $n,m$, attained by the same graph; uniqueness not stated as read). Part 2 here is an independent check with uniqueness, for $k\le40$.
- So counted as already known. New here at most: the exact thresholds 14, 19, 20, 21, 21, 25, 26, 27, 28, 28 for $k=6,\dots,15$, and explicit bounds to $k=40$.
