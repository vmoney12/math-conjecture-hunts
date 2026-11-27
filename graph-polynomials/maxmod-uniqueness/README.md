# Brown–Cameron's uniqueness conjecture for maximum-modulus independence roots fails at 6 and 7 vertices

## The conjecture

J. I. Brown and B. Cameron, *Maximum Modulus of Independence Roots of Graphs and Trees*, arXiv:1812.09775 (Dec 2018); Graphs and Combinatorics 36 (2020) 877–894.

For a graph $G$, the independence polynomial is
$$i(G,x)=\sum_{k\ge 0} i_k x^k,$$
where $i_k$ is the number of independent sets of size $k$.

$\operatorname{maxmod}(n)$ is the largest modulus of a root of $i(G,x)$ over all graphs $G$ on $n$ vertices.

The paper defines three families, each built from $k$ triangles:
- $G_1$ joins a central vertex to two of the three vertices of each of $k$ copies of $K_3$. It has $3k+1$ vertices and $i(G_1,x)=(1+3x)^k+x(1+x)^k$.
- $G_0$ joins one vertex of a $K_2$ to the central vertex of $G_1$. It has $3k+3$ vertices and $i(G_0,x)=(1+3x)^k(1+2x)+x(1+x)^{k+1}$.
- $G_2$ joins one vertex of another $K_2$ to the central vertex of $G_0$. It has $3k+5$ vertices and $i(G_2,x)=(1+3x)^k(1+2x)^2+x(1+x)^{k+2}$.

**Conjecture 4.3**, verbatim from the arXiv PDF: "The graphs $G_0$, $G_1$, and $G_2$ are the only graphs to achieve $\operatorname{maxmod}(n)$." No range of $n$ is attached. The companion bound, Conjecture 4.2, is stated "for $n\ge3$".

## Counterexamples

### $n=6$

Here $G_0$ has $k=1$, and $i(G_0,x)=1+6x+8x^2+x^3$.

$H_6$ is the 5-cycle $0\!-\!3\!-\!5\!-\!2\!-\!4\!-\!0$ plus a vertex $1$ joined to the two adjacent cycle vertices $3$ and $5$. Its edges are
$$03,\ 04,\ 13,\ 15,\ 24,\ 25,\ 35.$$

**Why $i(H_6,x)=i(G_0,x)$.**
- $H_6$ has 6 vertices and 7 edges, so $i_2=\binom62-7=8$.
- Exactly one 3-set is independent, $\{0,1,2\}$. Every other independent pair has no third vertex outside both neighbourhoods.
- So $i(H_6,x)=1+6x+8x^2+x^3=i(G_0,x)$.

**$H_6$ is not $G_0$.** The degree sequences differ: $H_6$ has $(2,2,2,2,3,3)$, while $G_0$ has $(1,2,2,3,3,3)$.

Since $H_6$ and $G_0$ have the same polynomial, they have the same roots. So if $G_0$ achieves $\operatorname{maxmod}(6)$, so does $H_6$.

**$G_0$ does achieve it.**
- Over all $2^{15}=32768$ labeled graphs on 6 vertices, $1+6x+8x^2+x^3$ is the only independence polynomial with a root of modulus above $2313/350\approx6.609$.
- Its largest root has modulus $\approx7.18421$. The runner-up value is $\approx6.03293$.
- So $\operatorname{maxmod}(6)\approx7.18421$, attained by exactly two graphs up to isomorphism: $G_0$ and $H_6$.
- The 720 labeled graphs with this polynomial split as $360+360$, since each of the two graphs has 2 automorphisms.

### $n=7$

Here $G_1$ has $k=2$, and $i(G_1,x)=1+7x+11x^2+x^3$.

$H_7$ is built from:
- a triangle $\{0,2,4\}$
- a diamond $K_4-e$ on $\{1,3,5,6\}$, where $5$ and $6$ are not adjacent
- the two edges $05$ and $26$

Its edges are
$$02,\ 04,\ 05,\ 13,\ 15,\ 16,\ 24,\ 26,\ 35,\ 36.$$

**$H_7$ is not $G_1$, yet $i(H_7,x)=i(G_1,x)$.**
- $H_7$ has degree sequence $(2,3,3,3,3,3,3)$.
- $G_1$ has a vertex of degree 4, giving $(2,2,3,3,3,3,4)$.

**$G_1$ achieves $\operatorname{maxmod}(7)$.**
- Over all $2^{21}$ labeled graphs on 7 vertices, $1+7x+11x^2+x^3$ is the only independence polynomial with a root of modulus above $4055/409\approx9.914$.
- The largest modulus is $\approx10.33185$. The runner-up value is $\approx9.49700$.
- The 1890 labeled graphs with this polynomial split as $630+1260$, since $G_1$ has 8 automorphisms and $H_7$ has 4.

### Where the twins come from

$G_0$, $G_1$ and $G_2$ grow by repeatedly adding a triangle $\{a,b,t\}$ with $a,b$ both joined to the centre $c$. Here is a variant of that step:
- join $a$ to $c$ and $b$ to a vertex $w$ not adjacent to $c$;
- the independence polynomial then changes by $x^2\big[i(G-N[c]-w)-i(G-c-N[w])\big]$.

Applying this to $G_1$ with $k-1$ triangles (with $w$ the free vertex of one triangle) gives a change of
$$x^2\big[(1+x)^{k-2}-(1+3x)^{k-2}\big].$$
This is zero only for $k=2$, which gives $H_7$. Applying it to the path $c\!-\!e\!-\!f$ (with $w=f$) gives a change of zero, which gives $H_6$. So these twins are small-case coincidences.

## What still holds

All of these come from nauty enumeration and `maxmod.py`. Floating-point root moduli are compared, and the top two values are well separated in every case.

| Statement | Checked for | Result |
|---|---|---|
| Conjecture 4.2: $\operatorname{maxmod}(n)\le$ the three-case bound | all graphs, $3\le n\le 10$ | holds, never with equality |
| Conjecture 4.3: uniqueness | $n=3,4,5,8,9,10$ | holds (one graph attains the maximum) |
| Conjecture 4.3: uniqueness | $n=6,7$ | **fails** (two graphs each) |
| No other graph shares $i(G_2,x)$, $k=2$ | all 192,788 graphs on 11 vertices with 14 edges | holds; $G_2$ is the only one |
| No other graph shares $i(G_0,x)$, $k=3$ | all 7,739,601 graphs on 12 vertices with 17 edges | holds; $G_0$ is the only one |
| Conjecture 4.4: trees, even $n\ge6$, $\operatorname{maxmod}_T(n)\le 2^{(n-4)/2}+(n+2)/2$ | all trees, $n\le 22$ | holds |
| Conjecture 4.5: $T_{(n-1)/2}$ and $T'_{(n-6)/2}$ are the only extremal trees | all trees, $5\le n\le 23$ | holds |

So the natural repair, "for $n\ge 8$", is consistent with everything computed here and remains open.

## Status before this work

- The arXiv text has no range of $n$ on Conjecture 4.3, and does not say how far the authors' Maple and nauty computations went.
- We could not read:
  - the published Graphs and Combinatorics full text (paywalled)
  - Cameron's 2019 Dalhousie thesis PDF
  - the list of 4 citing articles
- We found no source that mentions these small cases. "Open as stated" means open as far as this search could see. The published version may phrase Conjecture 4.3 differently.

## How it was checked

1. `verify.py` is pure Python with exact rationals and no libraries. Run it with `python3 -I verify.py` (about a minute); it ends with `ALL CHECKS PASSED`. Saved output is in `verify_output.txt`. It:
   - builds $G_0$, $G_1$, $H_6$, $H_7$ from edge lists and counts independent sets;
   - checks the paper's formulas and the degree sequences;
   - enumerates every labeled graph on 6 and 7 vertices;
   - certifies the gap with a Schur–Cohn test on $p(Rz)$ over $\mathbb Q$. The target polynomial is the only one with a root of modulus at least $R$.
2. `labeled.c` with `rank.py` is a second, separate enumeration of all labeled graphs on 6 and 7 vertices. It uses the recursion $i(G)=i(G-v)+x\,i(G-N[v])$ and reports the same polynomials and labeled counts.
3. The broader search used nauty `geng` and `gentreeg`, `treeindep.c` (a tree dynamic program, checked against brute force for $n=6,8,10$) and `maxmod.py`. Per-order top values are in `search-output/`.

Lean is not installed here, so there is no formal proof. The counterexample is small enough to check by hand.

Nothing has been posted anywhere.
