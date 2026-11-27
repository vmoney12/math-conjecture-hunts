# Maximum Euler–Sombor index with given order and girth (Khanra–Das Problem 1, left open by Das–Bera): solved for girth 3, 4 and every girth ≥ 7; girth 5 and 6 settled up to 17 vertices

Nov 26 2026, about 3:25 PM ET. Not posted anywhere. Literature check not exhaustive.

## The problem

$EU(G)=\sum_{uv\in E}\sqrt{d_u^2+d_v^2+d_ud_v}$.

- Khanra and Das, MATCH 94 (2025) 525–548, Problem 1: find the extremal values of $EU$ over connected graphs of order $n$ and girth $g$.
- Das and Bera, MATCH 95(3) (2026) 901–918 (arXiv 2606.26509), settle the **minimum** and list the **maximum** over connected graphs of given order and girth as open in their closing section.

Notation: $U(n,g)$ is the cycle $C_g$ with $n-g$ pendant vertices attached to one cycle vertex ($U(g,g)=C_g$). For $s=n-g\ge1$ and $D=s+2$,
$$EU(U(n,g))=s\sqrt{D^2+D+1}+2\sqrt{D^2+2D+4}+2\sqrt3\,(g-2).$$

## Results

| girth | maximiser (unique) | status |
|---|---|---|
| 3 | $K_n$ | proved, all $n\ge3$ |
| 4 | $K_{\lfloor n/2\rfloor,\lceil n/2\rceil}$ | proved, all $n\ge4$ |
| 5 | $U(n,5)$ for $n=5,6$ and $14\le n\le17$; other graphs for $7\le n\le13$ (Petersen graph at $n=10$) | exhaustive to $n=17$ |
| 6 | $U(n,6)$ for $n=6,7$ and $11\le n\le17$; other graphs for $n=8,9,10$ | exhaustive to $n=17$ |
| $\ge7$ | $U(n,g)$ | proved, all $n\ge g$ |

Conjecture: $U(n,5)$ is the unique maximiser for every $n\ge14$ and $U(n,6)$ for every $n\ge11$.

## Proof for girth 3

$f(a,b)=\sqrt{a^2+b^2+ab}$ is strictly increasing in each argument, so adding an edge strictly increases $EU$. Every graph of girth 3 is a spanning subgraph of $K_n$, which has girth 3.

## Proof for girth 4

Let $G$ be triangle-free with $m$ edges.

1. For an edge $uv$, $N(u)\cap N(v)=\emptyset$, so $d_u+d_v\le n$.
2. Hence $f(d_u,d_v)^2=(d_u+d_v)^2-d_ud_v\le n(d_u+d_v)-d_ud_v$, and summing, $\sum_e f^2\le nM_1-M_2\le mn^2-M_2$ (using $M_1=\sum_e(d_u+d_v)\le mn$).
3. **Lemma.** $M_2\ge 4m^3/n^2$ for every graph, with equality only for regular graphs without isolated vertices. Proof: $1/\sqrt{d_ud_v}\le\frac12(1/d_u+1/d_v)$ gives Randić index $R\le n/2$. With $x_e=\sqrt{d_ud_v}$, the power-mean inequality (quadratic mean $\ge$ harmonic mean) gives $M_2=\sum x_e^2\ge m^3/R^2\ge 4m^3/n^2$.
4. Cauchy–Schwarz: $EU(G)^2\le m\sum_e f^2\le m^2n^2-4m^4/n^2=:\varphi(m)^2$. $\varphi$ is increasing for $m\le n^2/(2\sqrt2)$, which covers every triangle-free graph ($m\le n^2/4$).
5. **Even $n$.** $\varphi(n^2/4)=\sqrt3\,n^3/8=EU(K_{n/2,n/2})$. If $EU(G)\ge EU(K_{n/2,n/2})$ then $m\ge n^2/4$, so $m=n^2/4$ and $G\cong K_{n/2,n/2}$ (Mantel).
6. **Odd $n=2a+1$.** Put $x=a(a+1)=\lfloor n^2/4\rfloor$, so $n^2=4x+1$ and $V:=EU(K_{a,a+1})=x\sqrt{3x+1}$. Then
$$(4x+1)\big(V^2-\varphi(x-1)^2\big)=15x^3+24x^2-22x+3>0,$$
so every triangle-free graph with fewer than $x$ edges has $EU<V$, and the only triangle-free graph with $x$ edges is $K_{a,a+1}$ (Turán).

$K_{\lfloor n/2\rfloor,\lceil n/2\rceil}$ has girth exactly 4, so it is the maximiser for girth 4.

## Proof for girth $g\ge7$

Let $G$ be connected of order $n$ and girth $g\ge7$, $s=n-g$, and $C$ a shortest cycle. For $s\le1$ the only such graph is $U(n,g)$, so let $s\ge2$.

**Three identities.**

- (F1) $C$ is induced and isometric: $d_G(x,y)=d_C(x,y)$ on $C$.
- (F2) For girth $\ge5$, each pair at distance 2 has exactly one common neighbour and adjacent pairs have none, so $\sum_x\binom{d_x}2=N_2$ and
$$M_1=n(n-1)-2N_{\ge3},$$
where $N_{\ge3}$ is the number of pairs at distance at least 3.
- (F3) With $\delta(a,b)=a+b-f(a,b)=\dfrac{ab}{a+b+f(a,b)}$, which is increasing in each argument, $EU=M_1-\sum_e\delta(d_u,d_v)$.

So
$$EU(U)-EU(G)=2E-\Big(\textstyle\sum\delta_U-\sum\delta_G\Big),\qquad E=N_{\ge3}(G)-N_{\ge3}(U).$$

**Step 1: counting far pairs.** Let $L_i$ be the vertices at distance $i$ from $C$, with $\ell=|L_1|$, $t_2=|L_2|$, $t_3=|L_{\ge3}|$. For $y\notin C$ let $S_y=\{c\in C:d(y,c)\le2\}$. Every claim below rests on one fact: a cycle shorter than $g$ is impossible, and an arc of $C$ has length at most $g/2$.

- (a) $y\in L_1$ has exactly one neighbour $c$ on $C$, and $S_y=\{c,c^-,c^+\}$. A second route $y$–$z$–$c''$ would close a cycle of length at most $g/2+3<g$.
- (b) $y\in L_2$ has $|S_y|\le2$. Two points of $S_y$ close a cycle of length $d_C+4$, so they are at least $g-4$ apart on $C$, and three points pairwise $g-4$ apart need $g\le6$.
- (c) $y\in L_{\ge3}$ has $S_y=\emptyset$.
- (d) $L_1$ has no internal edges.
- (e) Two $L_1$ vertices with different neighbours on $C$ are at distance at least 3 unless they have a common neighbour in $L_2$. Each $w\in L_2$ is the common neighbour of at most one such pair: by (b) and $C_4$-freeness, $w$ has at most two $L_1$ neighbours.

By (F1), $N_{\ge3}(G)=\frac{g(g-5)}2+\sum_{y\notin C}(g-|S_y|)+P$, where $P$ counts the far pairs outside $C$. Also $N_{\ge3}(U)=\frac{g(g-5)}2+s(g-3)$. Hence
$$E\ge t_2+3t_3+P.$$

**Step 2: $2E\ge\max(2,s-1)$ when $G\not\cong U$.**

- If every vertex of $L_1$ hangs on the same $c$ and $t_2=0$, then $G=U$ by (a), (d) and (F1).
- If every vertex of $L_1$ hangs on the same $c$ and $t_2\ge1$: take $y\in L_2$ adjacent to $z\in L_1$. Every other $z'\in L_1$ is at distance at least 3 from $y$, since otherwise there is a cycle $yzcz'$ of length 4 or $ywz'cz$ of length 5. So $P\ge\ell-1$ and $E\ge s-1$, $E\ge1$.
- If $L_1$ hangs on two or more cycle vertices: there are $X\ge\ell-1\ge1$ cross pairs, and by (e) at most $\min(X,t_2)$ of them are close. So $E\ge t_2+3t_3+X-\min(X,t_2)\ge\max(X,t_2)+3t_3$. That gives $E\ge1$ and $2E\ge(\ell-1)+t_2+6t_3\ge s-1$.

**Step 3: the $\delta$ terms.**
$$\textstyle\sum\delta_U=s\,\delta(s+2,1)+2\delta(s+2,2)+(g-2)\delta(2,2).$$
Edges of $C$ have both ends of degree at least 2, every other edge has one such end, and $m\ge n$. So
$$\textstyle\sum\delta_G\ge g\,\delta(2,2)+s\,\delta(1,2).$$
Since $\delta(a,1)<\tfrac12$ and $\delta(a,2)<1$,
$$\textstyle\sum\delta_U-\sum\delta_G<(\sqrt7-\tfrac52)s+4\sqrt3-6\approx0.1458\,s+0.9282.$$

**Step 4: conclusion.** $EU(U)-EU(G)>\max(2,s-1)-0.1458\,s-0.9282>0$ for every $s\ge2$. For $s\le7$ the maximum is $2>1.949$; for $s\ge8$ the difference is $0.854s-1.93>0$. So $U(n,g)$ is the unique maximiser. $\blacksquare$

**Where girth 5 and 6 differ.** For $g\le6$, claims (a), (b) and (d) can fail: a vertex next to $C$ can reach the antipodal cycle vertex in two steps, and $L_1$ can contain edges. Step 2's inequality then fails on some denser graphs (`results/proof_check_inequalities_n7_16.txt`); the small exceptions are among them, but so are graphs that $U(n,g)$ still beats.

## The girth 5 and 6 exceptions (exhaustive)

| $n$ | $g$ | max $EU$ | $EU(U(n,g))$ | edges | degrees | graph6 |
|---|---|---|---|---|---|---|
| 7 | 5 | 33.081597 | 30.140461 | 8 | 3,3,2^5 | `` FCR`o `` |
| 8 | 5 | 45.263496 | 39.585594 | 10 | 3^4,2^4 | `` G?q`qg `` |
| 9 | 5 | 57.330308 | 51.044264 | 12 | 3^6,2^3 | `HCOf@pS` |
| 10 | 5 | 77.942286 | 64.512183 | 15 | Petersen graph | `ICOf@pSb?` |
| 11 | 5 | 85.184692 | 79.986630 | 16 | 4,3^9,1 | `` J?`@F?kQck? `` |
| 12 | 5 | 99.422505 | 97.465832 | 18 | 4^3,3^6,2^3 | `K??ED@_MaiPc` |
| 13 | 5 | 119.758522 | 116.948592 | 21 | 4^3,3^10 | `L?AEB?oDCqHcIc` |
| 8 | 6 | 36.545699 | 33.604563 | 9 | 3,3,2^6 | `GCOf?w` |
| 9 | 6 | 43.926085 | 43.049696 | 10 | 4,3,2^6,1 | `` H?`@F?] `` |
| 10 | 6 | 56.188427 | 54.508366 | 12 | 4,4,2^8 | `` I?`@?boBo `` |

Every maximiser in the search is unique. From $n=14$ (girth 5) and $n=11$ (girth 6) up to $n=17$, the maximiser is $U(n,g)$, and every other graph is well below it: at girth 5 the runner-up is 2.86, 2.16 and 9.82 below $U(n,5)$ at $n=14,15,16$, and at girth 6 it is 2.41 below at $n=11$.

## Computations

- `code/eus.c` reads graph6, computes the girth by BFS, and records the maximum $EU$ per girth, the number of maximisers and their graph6 codes.
  - **Girth $\ge5$:** every connected graph from `geng -ctf` (triangle- and $C_4$-free), $n=5..17$. That is 177,086,792 graphs of girth 5 at $n=17$ (`results/max_eus_girth5plus_n5_17.txt`).
  - **Girth 4:** every connected triangle-free graph with $m\ge\lceil EU(K_{\rm bal})/n\rceil$, $n=9..15$. The bound is valid because $EU<mn$ when $d_u+d_v\le n$ (`results/max_eus_girth4_n9_15.txt`). Each maximum equals $EU(K_{\lfloor n/2\rfloor,\lceil n/2\rceil})$, e.g. 728 at $n=15$.
- `code/eg.c` covers every connected graph with $n\le10$ (all girths). The girth 3 and 4 maxima are $K_n$ and $K_{\lfloor n/2\rfloor,\lceil n/2\rceil}$ for every $n\le10$ (`results/all_connected_n4_10_by_girth.txt`).
- `code/check_thm.py` (networkx) is the second code path:
  - It recomputes $EU$ of every recorded maximiser from its graph6 code and checks connectivity and girth.
  - It tests isomorphism with $U(n,g)$ and checks the closed form.
  - It checks identity (F2)–(F3) on 300 random connected graphs of girth $\ge5$ (`results/check_thm_output.txt`).
- `code/pf.c` checks the two inequalities of Steps 2–3 on every connected graph of girth $\ge5$ with $n\le16$ (the $n=17$ run was stopped). For girth $\ge7$ there is no failure. For girth 5 and 6, Step 2 fails on some graphs (612 at $n=16$, girth 5), yet $U(n,g)$ still wins from $n=14$ and $n=11$ (`results/proof_check_inequalities_n7_16.txt`).
- `code/m2.c` checks the Lemma $M_2n^2\ge4m^3$: the minimum ratio is exactly 1 over all graphs $n\le9$, connected $n=10$, and connected triangle-free $n=11..13$ (`results/m2_lemma_check.txt`).

## Files

- `code/eus.c`, `code/run.sh`, `code/g4bounds.txt`, `code/eg.c`, `code/describe.py`, `code/check_thm.py`, `code/pf.c`, `code/m2.c`
- `results/max_eus_girth5plus_n5_17.txt`, `results/max_eus_girth4_n9_15.txt`, `results/all_connected_n4_10_by_girth.txt`, `results/check_thm_output.txt`, `results/proof_check_inequalities_n7_16.txt`, `results/m2_lemma_check.txt`
