# Sombor vertex-sum inequality (Milovanović et al., Conj. 3.1) holds for every 4 ≤ m ≤ 220 edges (computer-assisted); this also re-derives the maximum-Sombor result for ν-cyclic graphs for 7 ≤ ν ≤ 220

Nov 25, 2026 (started about 8:30 PM ET). Computer-assisted proof for bounded size, not a counterexample. Nothing has been posted or submitted anywhere.

## The two conjectures

**(B) Milovanović, Milovanović, Ali, Matejić**, Contrib. Math. 3 (2021) 59–67, Conjecture 3.1. For every $n$-vertex graph $G$ of size $m$ with $6\le m\le n-1$,
$$\sum_{v}\sqrt{(d_v+1)^2+(n-1)^2}\;\le\; m\sqrt{(n-1)^2+4}+\sqrt{(n-1)^2+(m+1)^2}+(n-m-1)\sqrt{(n-1)^2+1},$$
with equality iff the star $S_{m+1}$ is a component of $G$. The authors write that they have no proof. They show (their (6), (7)) that (B) implies (A).

**(A) Réti, Došlić, Ali**, Contrib. Math. 3 (2021) 11–18, Conjecture 2.1. For $6\le\nu\le n-2$, among connected $\nu$-cyclic graphs of order $n$, only $H_{n,\nu}=K_1\vee(K_{1,\nu}\cup(n-\nu-2)K_1)$ has maximum Sombor index $SO(G)=\sum_{uv\in E}\sqrt{d_u^2+d_v^2}$. Known for $\nu\le6$ ($\nu=6$: Das–Ghalavand–Ashrafi, Symmetry 13 (2021) 1830); Liu–You–Huang, MATCH 90 (2023) 495–504, call $\nu\ge7$ open.

## Result

1. **(B) holds for every $m$ with $4\le m\le 220$ and every $n\ge m+1$**, with equality only when $S_{m+1}$ is a component. (It is false at $m=3$: the triangle beats the star, e.g. by $0.0735$ at $n=4$. So the hypothesis $m\ge6$ could be $m\ge4$.)
2. **Hence (A) holds for $7\le\nu\le 220$ and every $n\ge\nu+2$**, using Lemma 3.5 of Réti–Došlić–Ali as published: the maximiser has a vertex of degree $n-1$. That lemma was not re-proved here. (A) itself is now claimed proved for all $\nu$ (see the last section), so this part is only an independent bounded check.

## Why (B) implies (A) (the paper's argument, spelled out)

If the maximiser $G$ has $d(v_1)=n-1$, put $H=G-v_1$: $n-1$ vertices, $\nu$ edges, $d_G(v)=d_H(v)+1$. Then
$$SO(G)=\sum_{v\in H}\sqrt{(n-1)^2+(d_H(v)+1)^2}+\sum_{uv\in E(H)}\sqrt{(d_H(u)+1)^2+(d_H(v)+1)^2}.$$
For the edge sum, $(d_u+1)+(d_v+1)\le\nu+3$ with both terms $\ge2$, so each term is at most $\sqrt{(\nu+1)^2+4}$, with equality for all edges iff $S_{\nu+1}$ is a component of $H$ (their Lemma 3.4). For the vertex sum, apply (B) to $H$ plus one isolated vertex ($n$ vertices, $m=\nu\le n-2$). The two bounds add up to $SO(H_{n,\nu})$ exactly, and equality forces $H=S_{\nu+1}\cup(n-\nu-2)K_1$, i.e. $G=H_{n,\nu}$.

## Proof of (B) for bounded m

Write $c=n-1$, $g(x)=\sqrt{(x+1)^2+c^2}$ and $h(x)=g(x)-g(0)=\dfrac{x(x+2)}{g(x)+g(0)}$. Then (B) says $F(G):=\sum_v h(d_v)\le m\,h(1)+h(m)$, the value of the star. ($n-m-1$ isolated vertices on the right match the zeros.)

**Step 1: reduce to threshold graphs.** $h$ is strictly convex ($h''=c^2/((x+1)^2+c^2)^{3/2}>0$), so $F$ is strictly Schur-convex in the degree sequence padded with zeros to length $n$. The graphical partitions of $2m$ that are maximal in the dominance order are exactly the degree sequences of threshold graphs (Ruch–Gutman 1979; Merris–Roby, JIPAM 6 (2005)). So every graph with $m$ edges is dominated by a threshold graph with $m$ edges, which has at most $m+1\le n$ non-isolated vertices, and Karamata gives $F(G)\le F(T)$, strictly unless the degree multisets agree. So it is enough to show $F(T)<m\,h(1)+h(m)$ for every threshold graph $T\ne S_{m+1}$ with $m$ edges.

**Step 2: list the threshold graphs.** Threshold graphs with $m$ edges and no isolated vertex correspond to sets $S$ of distinct positive integers with sum $m$ (vertex $p$ is added as a dominating vertex iff $p\in S$; $\deg p=\#\{s\in S:s>p\}+p\,[p\in S]$). There are $q(m)$ of them, $q$ = partitions into distinct parts; the star is $S=\{m\}$. For $m=200$ that is 487 million.

**Step 3: large n by an inequality.** Let $S_2=\sum_v d_v^2$ and $D=m^2+m-S_2$ (code checks $D\ge2$ for every non-star threshold graph). Using $h(x)\le\frac{x(x+2)}{2g(0)}$ and $\sqrt{A+\delta}\le\sqrt A+\frac{\delta}{2\sqrt A}$ on the star's terms,
$$2g(0)\Big(F(T)-m\,h(1)-h(m)\Big)\le -D+\frac{9m+m^2(m+2)^2}{2g(0)^2},$$
which is negative once $c\ge\sqrt{(9m+m^2(m+2)^2)/(2D)}$.

**Step 4: small n by computation.** For every non-star threshold graph with $m$ edges and every integer $c$ from $\max(N,m+1)-1$ up to that cutoff ($N$ = number of vertices of $T$), `code/a3thr3.c` evaluates the margin $F(T)-m\,h(1)-h(m)$ (table of $h$ built in long double, sums in double; margins are at least about $10^{-4}$ in size, rounding error below $10^{-10}$). Every margin is negative.

## Checks

- `results/thr3_6_60.txt`, `thr3_61_200.txt`, `thr3_201_220.txt`: the worst margin for each m (every one negative; at m = 220 it is −0.1297, over 1.59 billion threshold graphs). Run finished about 12:15 AM ET, Nov 26.
- `code/a3thr3.c` (with the cutoff) and `code/a3thr2.c` (no cutoff, every $c$ up to $m(m+2)/2+2$) agree on $m\le60$; `a3thr2` also ran to $m=96$ and $111$ with no violation.
- `code/thr_check2.py`: independent path for $m\le26$. Builds each threshold graph with networkx, confirms it is a threshold graph with $m$ edges, reads the degrees from the graph, and evaluates the margin in 50-digit mpmath at every $c$ to the cutoff. All negative; the closest is $K_4$ at $m=6$, $n=7$: margin $-0.0742$ (star $47.167$ vs $K_4\cup3K_1$ $47.093$).
- `code/a3full.py`: without the threshold reduction, every graphical degree sequence with $6\le m\le16$ and every $n\le5000$; `code/a3.py`: $m\le22$ at sample $n$. Both negative. The worst sequences found there, $(m-1,2,2,1^{m-3})$ and $K_4$, are threshold, as Step 1 predicts.

## Limits

- Not a proof for all $m$. The obvious per-edge and merge arguments fail (the pairwise inequality $\varphi(a)+\varphi(b)\le\varphi(1)+\varphi(a+b-1)$ for $\varphi=h(x)/x$ is false, and merging the smallest part of $S$ into the largest can lower $F$, e.g. $\{3,2,1\}\to\{4,2\}$).
- (A) for $\nu\le 220$ rests on Réti–Došlić–Ali's Lemma 3.5. Exhaustive search over all connected graphs with $n\le10$ (earlier side check) also found $H_{n,\nu}$ as the unique maximiser.

## Is it still open?

As of the checks on Nov 25, 2026:

- **(A) is claimed proved** for every $0\le\nu\le n-2$ by Lecomte, *AIMS Mathematics* 11(11) (2026) 37434–37464, Theorem 7.2. We have not checked that proof line by line. Before it, Liu–You–Huang (MATCH 90, 2023) called $\nu\ge7$ open.
- **(B) still looks open.** Its authors state it without proof, and the literature search found no paper that proves or refutes it. Not read: every paper citing Contrib. Math. 3 (2021) 59–67.
