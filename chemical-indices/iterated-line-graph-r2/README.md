# A tree with a degree-4 vertex whose second-order Wiener ratio is below the path's: answer "yes" to Ghebleh–Kanso, Problem 1

Nov 25, 2026 (about 10:55 PM ET). Exact integer computation, checked by a second code path. Nothing has been posted or submitted anywhere.

**Status: looks still open in print.** Problem 1 is posed in Ghebleh–Kanso (arXiv 2401.12370; Comput. Appl. Math. 44(3), 2025, per Crossref). The paper says all its examples have maximum degree 3 and asserts, without proof, that balanced subdivisions of $K_{1,4}$ stay above the path. No later paper answering it was found (see the last section).

## The question

$R_2(G)=W(L^2(G))/W(G)$, where $L^2$ is the second iterated line graph. For the path, $R_2(P_n)=\frac{(n-2)(n-3)}{n(n+1)}$.

Hriňáková–Knor–Škrekovski conjectured that $P_n$ minimises $R_2$ over trees (and over connected graphs). Ghebleh–Kanso refuted this with trees of maximum degree 3 for every $n\ge22$ (e.g. the spider $T_{7,7,7}$). Their inequality (1) is "$R_2(T)<R_2(P_n)$", and their concluding section asks:

> Problem 1: Is there any tree T with Δ(T)≥4 that satisfies inequality (1)?

(Quoted from the arXiv LaTeX source, read through a fetch tool; check against the PDF before quoting.)

## Answer: yes

Let $T(\ell_1,\dots,\ell_6)$ be the tree made of a path $A\!-\!B\!-\!C$ with two pendant paths at each of $A$, $B$, $C$, of lengths $\ell_1,\ell_2$ (at $A$), $\ell_3,\ell_4$ (at $B$), $\ell_5,\ell_6$ (at $C$). Then $B$ has degree 4 and $A$, $C$ have degree 3.

**Smallest example found, $n=58$:** $T(9,9,10,9,9,9)$ has
$$W(T)=15912,\qquad W(L^2(T))=14321,\qquad R_2(T)=\tfrac{14321}{15912}\approx0.900013<\tfrac{1540}{1711}=R_2(P_{58})\approx0.900058.$$
(Cross-multiplied: $14321\cdot1711=24{,}503{,}231<24{,}504{,}480=1540\cdot15912$.)

**An infinite family with a proof (given the polynomial formulas).** Take all six legs equal to $L$, so $n=6L+3$. Then
$$W(T_L)=16L^3+40L^2+24L+4,\qquad W(L^2(T_L))=16L^3+19L^2+39L+40,$$
and
$$W(P_{n-2})\,W(T_L)-W(L^2(T_L))\,W(P_n)=2(2L+1)(3L+1)\big(15L^3-115L^2-194L-80\big).$$
The cubic has a single real root, $L\approx9.145$, so $R_2(T_L)<R_2(P_{6L+3})$ for every $L\ge10$ ($n=63,69,75,\dots$) and fails for $L\le9$. Asymptotically $1-R_2(T_L)\sim\frac{21}{16L}=\frac{7.875}{n}$ against $\frac6n$ for the path.

**Every order from 58 on (computed):** for each $58\le n\le300$, a $T(\ell_1,\dots,\ell_6)$ with legs chosen by local search satisfies $R_2(T)<R_2(P_n)$, with no exception (`results/every_58_300.txt`). For $50\le n\le57$ the same search finds nothing below the path.

## Smaller orders

- Every tree with $n\le22$ (exhaustive, `results/r2_*.txt`): no tree with $\Delta\ge4$ satisfies (1). The best degree-4 tree at $n=22$ has $R_2=959/1196\approx0.8018$ against $0.7510$ for the path.
- Side result: no tree at all with $n\le21$ satisfies (1), and at $n=22$ exactly one tree does, $T_{7,7,7}$ ($1071/1428=3/4$). So 22 is the smallest order of a counterexample to the tree conjecture for $k=2$, and the example there is unique. Ghebleh–Kanso give 22 but do not claim it is smallest.
- For $23\le n\le57$ only heuristic search was done (subtree-move descent restricted to $\Delta\ge4$, and leg optimisation over several shapes with one degree-4 vertex and up to four degree-3 vertices). Nothing below the path was found. So 58 is the smallest order *found*, not proved smallest.

## Why it works (first-order picture)

For a tree with boundedly many branch vertices, $W(T)-W(L^2(T))=\sum_{\text{leaves }\ell}D(\ell)-\sum_{v}\big(\binom{d_v}2-1\big)D(v)+O(n)$, where $D(x)=\sum_u d(x,u)$. A single degree-4 centre costs weight 5 and, with four balanced legs, ties the path at first order (this is the $K_{1,4}$ remark in the paper; we find $R_2-R_2(P_n)\approx+25/n^2$). Splitting the branching into a degree-4 vertex flanked by two adjacent degree-3 vertices with six legs gives first-order coefficient $7.875>6$, so it beats the path for large $n$.

## How it is computed

- `code/r2.c`, `code/r2v.c`: all-pairs BFS on $T$; edge–edge distances $d_L(e,f)=1+\min$ over endpoint pairs; vertices of $L^2$ are pairs of adjacent edges, and $d_{L^2}=1+\min$ of the four $d_L$ values between their edges. Exact 64-bit sums, comparisons by 128-bit cross-multiplication.
- `code/skel.py`: builds skeleton trees with given segment lengths and optimises leg lengths.
- `code/poly.py`: interpolates $W$ and $W(L^2)$ for the equal-leg family on $L=2,\dots,7$ and confirms the cubics against direct computation at $L=1,\dots,12,20,37,50$ (`results/poly_equal_legs.txt`).

## Checks

- `code/nxcheck.py`: networkx builds $L(L(T))$ explicitly and computes Wiener indices; same numbers for $n=58$, $60$, $63$ (`results/nx_verify.txt`).
- `code/chk.py`: `r2` agrees with networkx on 40 random trees ($5\le n\le16$), and reproduces $R_2(T_{7,7,7})=3/4$ from the paper.
- Exhaustive tree counts match the known numbers of trees (e.g. 2,144,505 at $n=21$, 5,623,756 at $n=22$).

## Limits

- 58 is not proved minimal; orders 23–57 were searched heuristically only.
- The two cubic formulas were obtained by interpolation and confirmed at 15 values of $L$; they are polynomial in $L$ by construction (segment lengths linear in $L$), but a hand derivation is not written out here.

## Is it still open?

Checked Nov 25, 2026:

- Ghebleh–Kanso (arXiv 2401.12370 v1) pose Problem 1 and say only that balanced $K_{1,4}$-type trees stay above the path. No version note answering it was seen; the published Comput. Appl. Math. text was not read.
- Hriňáková–Knor–Škrekovski (Art Discrete Appl. Math., "On a conjecture about the ratio of Wiener index in iterated line graphs"): the original conjecture; abstract only.
- Searches for follow-ups (iterated line graph, second-order Wiener ratio, degree 4, counterexample) found nothing else on $R_2$. Not read: every paper citing Ghebleh–Kanso.
