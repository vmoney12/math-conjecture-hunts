# Su–Deng (MATCH 2026) Theorem 4(iii) is false: six minimum bounds for trees with k pendent vertices fail for every n and k

Nov 26 2026, about 2:35 AM ET. Computer-checked (exhaustive search, an exact tree DP, and hand-built trees in exact arithmetic). Not posted anywhere.

## The paper

Z. Su, H. Deng, *On the Minimum Vertex-Degree-Based Topological Indices of Trees with Given Pendent Vertices*, MATCH Commun. Math. Comput. Chem. 95 (2026) 179–192, doi 10.46793/match.95-1.17225 (received July 15, 2025).

For $IT_f(T)=\sum_{uv\in E(T)} f(d_u,d_v)$ over trees $T\in\mathcal T_{n,k}$ (order $n$, $k$ pendent vertices, $3\le k\le (n+2)/3$), and also over chemical trees, Theorem 4 says:

- (i) indices No. 1–6 of Table 1: $IT_f\ge k f(1,2)+k f(2,3)+(k-3)f(3,3)+(n-3k+2)f(2,2)$;
- (ii) No. 7–9: $IT_f\ge k f(1,2)+(n-4k+5+m_{33})f(2,2)+(3k-6-2m_{33})f(2,3)+m_{33}f(3,3)$, equality iff $m_{12}=k$, $m_{22}=n-4k+5+m_{33}$, $m_{23}=3k-6-2m_{33}$, $0\le m_{33}\le k-3$;
- (iii) No. 10–15: $IT_f\ge k f(1,2)+(3k-6)f(2,3)+(n-4k+5)f(2,2)$, equality iff $m_{12}=k$, $m_{23}=3k-6$, $m_{22}=n-4k+5$.

Theorem 4 is presented as an application of the paper's Theorem 1, whose hypotheses (including $g(1,x)\ge g(1,2)$ for $x\ge2$) are said to hold by Proposition 3; the proof of Proposition 3 checks the Euler Sombor index only and says the rest are analogous.

Rows of Table 1 used in case (iii): No. 10 reciprocal Randić $\sqrt{xy}$, No. 11 first hyper-Zagreb $(x+y)^2$, No. 12 first Gourava $x+y+xy$, No. 13 product-connectivity Gourava, No. 14 exponential reciprocal sum-connectivity, No. 15 exponential inverse degree. Rows 11 and 12 are polynomials and certain. The PDF text loses radicals and fractions in the table, so for rows 10, 13, 14, 15 both natural readings were tested (see below); the result is the same either way.

## Counterexample (smallest)

$n=7$, $k=3$: the spider $S(1,1,4)$ (a vertex of degree 3 with two leaves and one path of four more vertices; graph6 `FhI?G`, file `results/S114_n7_k3.g6`). The claimed extremal tree is the spider $S(2,2,2)$.

| index | $S(1,1,4)$ | claimed minimum |
|---|---|---|
| first hyper-Zagreb $(x+y)^2$ | 98 | 102 |
| first Gourava $x+y+xy$ | 46 | 48 |
| reciprocal Randić $\sqrt{xy}$ | $4+2\sqrt3+\sqrt2+\sqrt6\approx 11.3278$ | $3\sqrt2+3\sqrt6\approx 11.5911$ |

The tree has maximum degree 3, so it is also a chemical tree.

## Every n and every k in the theorem's range

Let $\delta_f=f(1,3)+f(2,2)-f(1,2)-f(2,3)$. For all six case-(iii) indices, $\delta_f<0$ (hyper-Zagreb $-2$, Gourava $-1$, reciprocal Randić $2+\sqrt3-\sqrt2-\sqrt6<0$ because $(2+\sqrt3)^2=7+4\sqrt3<8+4\sqrt3=(\sqrt2+\sqrt6)^2$; rows 13–15 numerically, under both readings).

For $k\ge4$ and $n\ge 3k-2$ take the tree $C(n,k)$: $k-2$ vertices of degree 3 joined in a row by $k-3$ paths, each with at least one internal vertex (the $n-2k+2$ degree-2 vertices are spread over these paths), two leaves on each end vertex of the row and one leaf on each other one. Then $m_{13}=k$, $m_{23}=2k-6$, $m_{22}=n-3k+5$, and

$$IT_f(C(n,k))=k f(1,3)+(2k-6)f(2,3)+(n-3k+5)f(2,2)=\text{claimed bound}+k\,\delta_f .$$

For $k=3$ the spider $S(1,1,n-3)$ gives claimed bound $+\,2\delta_f$. So the bound fails, by $k|\delta_f|$, for every $n$ and $k$ with $3\le k\le(n+2)/3$, for all six indices, among chemical trees too. For hyper-Zagreb and Gourava this is just integer counting.

## The true minimum (computer, for these three indices)

The exact rooted-tree DP (`code/dpg.c`, the same program as the ABS work, all trees, any maximum degree) gives the minimum for every $(n,k)$ with $k\le40$, $n\le130$ (2603 pairs). For reciprocal Randić, hyper-Zagreb and first Gourava, the minimum equals $IT_f(C(n,k))$ in all 2603 pairs ($k\ge4$), and $IT_f(S(1,1,n-3))$ for $k=3$. So the extremal trees have every leaf on a degree-3 vertex, the opposite of the paper's "every pendent edge subdivided" structure. This is computer evidence only, not a proof.

## Why the proof fails

The hypothesis $g(1,x)\ge g(1,2)$ of Theorem 1 is false for every case-(iii) index, so Proposition 3(iii) is wrong. With $g(x,y)=f(x,y)+f(3,3)-2f(2,3)+6\big(\tfrac{x+y}{xy}-1\big)(f(3,3)-f(2,3))$: hyper-Zagreb $g(1,2)=28>g(1,3)=24$; Gourava $g(1,2)=10>g(1,3)=8$; the others in `results/exhaustive_n15_alternative_readings.txt`. Theorem 1 itself is not contradicted by this.

## Smaller issues found on the way

- Theorem 4(ii) (first Zagreb, forgotten, modified first Zagreb): the bound is right, but the "equality iff" is false. These indices depend only on the degree sequence, so every tree with $k$ leaves, $k-2$ vertices of degree 3 and the rest of degree 2 attains the bound, including trees with a leaf on a degree-3 vertex ($S(1,1,4)$ again: $M_1=24$, $m_{12}=1\ne3$).
- Proposition 3 groups rows 7–10 and 11–16, while Theorem 4 groups 7–9 and 10–15, and Table 1 has 15 rows.
- Theorem 4(i), rows 1–6, holds in every check (exhaustive $n\le15$; DP $k\le40$, $n\le130$ for row 1). Row 1 under the other reading $1/\sqrt{x+y}$ (the ordinary sum-connectivity index) would fail, but that reading contradicts Proposition 3's $g(2,2)<0$ and the index's name, so it is not the paper's.

## Checks

- `code/check.py`: exhaustive over all trees with $n\le15$ (nauty gentreeg), all 15 rows, at 40 digits. Output `results/exhaustive_n15_all15rows.txt`: rows 10–15 break the bound in all 18 pairs $(n,k)$; rows 7–9 have equality outside the stated set in all 18.
- `code/variants.py`: the same for both readings of each uncertain row. Output `results/exhaustive_n15_alternative_readings.txt`.
- `code/family.py`: builds $C(n,k)$ and $S(1,1,n-3)$ by hand in networkx, checks tree, order, leaves and maximum degree, and evaluates both sides in exact sympy arithmetic for 11 pairs up to $n=300$, $k=60$. Output `results/explicit_family_exact.txt`.
- `code/dpg.c` (usage `./dpg rr|hm|go1 n 40 130`): exact DP. Comparison in `results/dp_vs_claimed_bound.txt`.
- Graph files: `results/S114_n7_k3.g6`, `results/C_n58_k20.g6`.

## Literature check

Searched Nov 26 for errata or comments on this paper and for earlier results on these minima. Found none. Goubko's 2014 MATCH paper (with its erratum) on minimum degree-based indices with given pendent vertices treats first and second Zagreb and vertex-additive indices only, not these six. The paper is recent (2026), so a correction may not exist yet.
