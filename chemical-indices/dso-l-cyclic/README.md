# Minimum diminished Sombor index of ℓ-cyclic graphs: the "connected" version holds (short proof)

Nov 25, 2026 (about 8:20 PM ET). A proof, not a counterexample. Nothing has been posted or submitted anywhere.

## The question

$DSO(G)=\sum_{uv\in E}\dfrac{\sqrt{d_u^2+d_v^2}}{d_u+d_v}$.

Alotaibi, Alanazi, Hassan, Ali, "On the diminished Sombor index of fixed-order molecular graphs with cyclomatic number at least 3" (arXiv 2509.12294), Theorem 2: for a *molecular* graph (connected, $\Delta\le4$) of order $n$ with cyclomatic number $\ell$ and $n\ge2(\ell-1)\ge4$, the minimisers are the 3-regular graphs when $n=2(\ell-1)$, and otherwise exactly the graphs with $\delta=2$, $\Delta=3$, $m_{3,3}=3\ell-4$, $m_{2,3}=2$, $m_{2,2}=n-2\ell+1$, where $DSO=\frac{n+\ell-3}{\sqrt2}+\frac{2\sqrt{13}}5$. Their concluding remarks: "if the text 'molecular' is replaced with 'connected' in Theorem 2, then it is expected that the resulting statement remains valid." They say the missing piece is a general form of their Lemma 2.

## Result

**The statement holds for all connected graphs**, with no degree bound. For a connected graph with $n$ vertices, cyclomatic number $\ell$ and $n\ge2(\ell-1)\ge4$:

- if $n=2(\ell-1)$: $DSO(G)\ge\frac{m}{\sqrt2}$, with equality iff $G$ is 3-regular;
- if $n>2(\ell-1)$: $DSO(G)\ge\frac{n+\ell-3}{\sqrt2}+\frac{2\sqrt{13}}5$, with equality iff $\delta=2$, $\Delta=3$, $m_{3,3}=3\ell-4$, $m_{2,3}=2$, $m_{2,2}=n-2\ell+1$.

## Proof

Write $f(t)=\frac{\sqrt{1+t^2}}{1+t}$. For an edge with degrees $x\le y$ its term is $f(y/x)$, and $f$ is strictly increasing on $[1,\infty)$ with $f(1)=\frac1{\sqrt2}$. So with the *excess* $\varepsilon(x,y)=f(y/x)-\frac1{\sqrt2}\ge0$,
$$DSO(G)=\frac m{\sqrt2}+\sum_{uv\in E}\varepsilon(d_u,d_v),\qquad m=n+\ell-1,$$
and an edge has zero excess iff its ends have equal degree. The values needed: $\varepsilon(2,3)=\frac{\sqrt{13}}5-\frac1{\sqrt2}\approx0.014003$ and $\varepsilon(1,2)=\frac{\sqrt5}3-\frac1{\sqrt2}\approx0.038249$.

*Case $n=2(\ell-1)$.* The average degree is $2m/n=3$. Total excess is $0$ iff every edge joins equal degrees, which for a connected graph means regular, i.e. 3-regular.

*Case $n>2(\ell-1)$.* The average degree is $2+\frac{2(\ell-1)}n\in(2,3)$, so some vertex has degree $\le2$ and some has degree $\ge3$.

1. If some vertex has degree 1, its edge goes to a vertex of degree $d\ge2$ (as $G\ne K_2$), with excess $\varepsilon(1,d)\ge\varepsilon(1,2)\approx0.03825>2\varepsilon(2,3)\approx0.02801$.
2. Otherwise let $V_2$ be the (non-empty) set of degree-2 vertices; the rest have degree $\ge3$ and are also present. Counting degrees inside $V_2$, $2|V_2|=2m(V_2)+e(V_2,\overline{V_2})$, so the number of edges leaving $V_2$ is even; it is positive because $G$ is connected; so it is at least 2. Each leaving edge has excess $\varepsilon(2,d)\ge\varepsilon(2,3)$. Hence total excess $\ge2\varepsilon(2,3)$, which is the stated bound since $\frac m{\sqrt2}+2\varepsilon(2,3)=\frac{n+\ell-3}{\sqrt2}+\frac{2\sqrt{13}}5$.

*Equality.* Equality forces case 2 with exactly two edges leaving $V_2$, both to degree-3 vertices, and every other edge joining equal degrees. Deleting those two edges leaves regular components; a component of degree $d\ge4$ would then have no edge to the rest of $G$, contradicting connectivity. So all degrees are 2 or 3 and $m_{2,3}=2$. The degree sum gives $n_3=2(\ell-1)$, then $m_{3,3}=\frac{3n_3-2}2=3\ell-4$ and $m_{2,2}=m-2-m_{3,3}=n-2\ell+1$. Conversely every graph with these counts attains the bound, and one exists: remove an edge $xy$ from a 3-regular graph on $2\ell-2\ge4$ vertices and join $x$ to $y$ by a path through the $n-2\ell+2\ge1$ new vertices. $\blacksquare$

The argument never uses $\Delta\le4$; this is the general form of their Lemma 2 that the paper says is missing.

## Check

`dso.c`: exhaustive over all connected graphs $n\le10$. For every $(n,\ell)$ with $\ell\ge3$, $n\ge2(\ell-1)$, the minimum and the edge-type counts of every minimiser match the statement (e.g. $n=10$, $\ell=5$: minimum $9.927501884424$, 23 minimisers, all with $m_{2,2}=1$, $m_{2,3}=2$, $m_{3,3}=11$).

## Is it still open?

Stated as an expectation in the concluding remarks of arXiv 2509.12294 (v1, Sep 2025; their Theorem 2 covers $\Delta\le4$ only). We did not search for later papers proving the general case. It may be a routine step for the authors.
