# Teimoori Faal's clique-root conjectures are false (6 and 7 vertices)

## Definitions (as in the papers)

$C(G,x)=1+\sum_{i\ge1}c_i(G)x^i$, where $c_i$ is the number of $i$-vertex cliques. A real root of $C$ is a *clique root*; "$G$ has only clique roots" means every root of $C(G,x)$ is real. A graph is *flat* if every edge lies in at most two triangles. A triangle $uvw$ is *isolated* if $N(u)\cap N(v)\cap N(w)=\emptyset$; an edge $uv$ is *isolated* if $N(u)\cap N(v)=\emptyset$.

Sources: H. Teimoori Faal, "On Clique Roots of Flat Graphs", arXiv 2112.09721 (Dec 2021); "Sums of Polynomials and Clique Roots", arXiv 2112.09744 (Dec 2021). The author's Feb 2026 paper (arXiv 2602.24151) still cites the $K_4$-free flat result as proved. I found no published refutation.

## Counterexamples

**Conjecture 4.1 of 2112.09744** ("Let G be a connected $K_4$-free graph, then G has only clique roots"). Take the octahedron $K_{2,2,2}$ and attach one pendant vertex (graph6 `FEr^o`). It is connected and $K_4$-free, and
$$C(G,x)=1+7x+13x^2+8x^3,$$
whose discriminant is $-107<0$, so it has only one real root. Exhaustive search: no connected $K_4$-free counterexample has 6 or fewer vertices; at 7 vertices there are exactly two (`FEr^o` and `FEvvW`, $C=1+7x+14x^2+9x^3$); at 8 there are 37.

**Conjecture 1 of 2112.09721** ("The class of 2-connected $K_5$-free flat graphs without isolated triangles has only clique roots", with the added claim that $-1$ is always a double root) and **Conjecture 4.2 of 2112.09744** (the same without the isolated-triangle condition). Take $K_4$ on $\{a,b,c,d\}$ and add a path $a-p-q-b$ (graph6 `EQyw`). It is 2-connected, $K_5$-free and flat (the edge $ab$ lies only in the two triangles $abc$, $abd$), and every triangle is inside the $K_4$, so its common neighbourhood is the fourth vertex and no triangle is isolated. Then
$$C(G,x)=1+6x+9x^2+4x^3+x^4,$$
with discriminant $-1328$, two real roots ($\approx-0.660,-0.252$) and two complex roots ($\approx-1.544\pm1.906i$). Also $C(G,-1)=1\ne0$. It is the only counterexample on 6 or fewer vertices. Counts for Conjecture 4.2's class: 1, 7, 65, 781 counterexamples at $n=6,7,8,9$ (some of those at 7 and up have isolated triangles; many do not). Another example is a ring of four $K_4$'s, each sharing one vertex with the next (12 vertices, $C=1+12x+24x^2+16x^3+4x^4$, two real roots).

**Theorems in 2112.09721 that are also false.**
- Theorem 3.3 ("Let $G$ be a $K_4$-free flat graph. Then, the graph $G$ has only clique roots") and Theorem 3.2 ($K_4$-free flat graphs in which no isolated edge lies in an induced cycle): `FEr^o` is $K_4$-free and flat, and its only isolated edge is the pendant edge, which lies on no cycle.
- Theorem 3.1 ($K_4$-free flat graphs without isolated edges have only clique roots and the root $-1$): the octahedron itself has $C=(1+2x)^3$, so $C(-1)=-1\ne0$; and at 8 vertices `GCXb^w` ($C=1+8x+15x^2+9x^3$, one real root) breaks the main claim. Counts of connected counterexamples: 1, 4, 17 at $n=8,9,10$.

**Smaller remarks.**
- Conjecture 2 of 2112.09721 ("Any flat graph is a balanced graph") uses $D=\lvert\sum_{i\text{ odd}}c_i-\sum_{i\text{ even}}c_i\rvert$ and calls $G$ balanced when $D=1$. The paper says the classes of Theorems 3.1–3.2 (where $C(-1)=0$) have $D=1$, which forces the sums to start at $i=1$, so $D=\lvert 1-C(G,-1)\rvert$. Then $C_4$ ($D=0$) and $K_2$ ($D=2$) are flat and not balanced. The statement is too loosely defined to count as a real counterexample.
- Question 4.1 of 2112.09744 ("Is there any 2-connected non-chordal $K_5$-free graph which has only clique roots?") has answer yes: $C_4$, with $C=(1+2x)^2$.

## Method

`search.py` reads graph6 from `nauty-geng` (`-c` connected, `-C` 2-connected, `-d2`), counts cliques with networkx, applies each conjecture's hypotheses exactly (flatness, $K_4$/$K_5$-freeness, isolated triangles, isolated edges), screens roots with numpy using a loose threshold, and confirms every flagged polynomial with an exact sympy real-root count (with multiplicity). `verify.py` recomputes the named examples by hand-built constructions. Ranges: connected $K_4$-free graphs $n\le8$; 2-connected flat $K_5$-free graphs $n\le9$; connected $K_4$-free flat graphs without isolated edges $n\le10$.

## The chordal conjectures are true (short proof)

**Claim.** ArXiv 2112.09744 Conjecture 4.3 ("The class of $l$-connected chordal graphs which are $K_{l+3}$-free has only clique roots") holds for every $l\ge1$. So do arXiv 2206.02044 Conjecture 1 (3-trees) and Conjecture 2 (connected $K_5$-free chordal graphs with $-1$ a clique root of multiplicity 2).

**Identity.** Let $G$ be connected and chordal, with clique tree $T$: maximal cliques $Q_1,\dots,Q_N$ and, for each tree edge, the separator $S_j=Q_a\cap Q_b$. For any clique $K$ of $G$ (including $\emptyset$), the maximal cliques containing $K$ form a subtree of $T$, whose edges are exactly the tree edges with $K\subseteq S_j$. A tree has one more vertex than edge, so summing $x^{|K|}$ over all cliques gives
$$C(G,x)=\sum_{i}(1+x)^{|Q_i|}-\sum_{j}(1+x)^{|S_j|}.$$
(`chordal_identity.py` checks this on 3000 random chordal graphs.)

**Proof of the claim.** Put $y=1+x$. If $G$ is $l$-connected and not complete, every minimal separator has at least $l$ vertices, so every maximal clique has $l+1$ or $l+2$ vertices (it is $K_{l+3}$-free), and every separator has $l$ or $l+1$ vertices, the latter only between two $(l+2)$-cliques. Let $a,b$ count the maximal cliques of sizes $l+2,l+1$ and $c,d$ the separators of sizes $l+1,l$. Then
$$C(G,x)=y^{l}\,(a y^{2}+(b-c)y-d).$$
If $a>0$ the quadratic has discriminant $(b-c)^2+4ad\ge0$; if $a=0$ then $c=0$ and the factor is linear. Either way every root is real, and $x=-1$ is a root of multiplicity at least $l$. Complete graphs give $(1+x)^m$. For 2206.02044 Conjecture 2, multiplicity at least 2 at $x=-1$ forces no separators of size 1, i.e. $G$ is 2-connected (or $K_2$), which is the case $l=2$. A 3-tree is the case $l=3$ with all cliques of size 4 and all separators of size 3, giving $C=(1+x)^3(1+(n-3)x)$.

## The two 2026 papers (arXiv 2602.18771 and 2602.24151), checked Nov 26

Notation (2602.24151): $C_B(G;x,y)=\sum_{K\text{ clique}}x^{|K|}y^{|K\cap B|}$. Real stable is meant in the usual sense: no zero with $\operatorname{Im}x>0$ and $\operatorname{Im}y>0$ (Definition 2.4 there).

**False, with tiny counterexamples (all checked in exact arithmetic by teimoori2026.py):**
- **Theorems 4.1 and 4.8 of 2602.24151** (triangle-free graphs, and $r$-connected $K_{r+3}$-free chordal graphs, have real stable $C_B$ for every $B$). Take $K_1$ with $B=V$: $C_B=1+xy$, zero at $x=y=i$. The paper's own Example 4.5 polynomial $1+2x+2xy+3x^2y+x^2y^2+x^3y^2$ (a triangle with a pendant vertex, $B=\{v_2,v_3\}$), which it calls real stable, also vanishes at $(i,i)$. More generally $C_V(G;x,y)=C(G;xy)$ is never real stable. stab.py certifies failure through a non-real root of $C_B(G;t,t)$. For $r=1$ at 7 vertices this certifies 15,147 of the 15,748 pairs with $B\ne\emptyset$; for $r=2$, 6,797 of 6,985. The case $B=\emptyset$ is true (see the chordal proof above).
- **Theorem 5.6 of 2602.24151** ($\zeta_G(B;y)\ge-1/D(y)$): $K_2$, $B=V$, $y=1$ gives $C=(1+x)^2$ and $\zeta=-1<-\tfrac12$. It fails for every complete graph.
- **Proposition 6.1, Theorem 6.4 and Corollary 6.5 of 2602.24151** (weight and homomorphism monotonicity):
  - Prop 6.1: $K_1$ with weights 1 and 2, at $y=2$, $x=-1$, gives $-1\le-3$.
  - Thm 6.4: two isolated vertices mapped onto $K_1$, at $x=1$, $y=3$, gives $10\le7$.
  - Cor 6.5 fails for the same pair whenever $y>2$, since $-\tfrac1{2y}<-\tfrac1{y^2}$ there.
- **Lemma 2.3 of 2602.18771** (edge deletion), as printed: $K_2$ with $B=\{v\}$ gives $1+x$ and $1+x+x^2$.

**True, though the printed proofs have gaps** (sweep.py, all graphs up to 8 vertices; each also follows from known facts about independence polynomials, using $C(G;x)=I(\bar G;x)$):
- 2602.18771 Theorems 2.4 to 2.6: a real root in $[-1,0)$, and the two monotonicity results.
- 2602.18771 Theorem 4.3 (homomorphism monotonicity), checked on quotients by independent sets.
- 2602.24151 Proposition 3.5, $\alpha_B\le-1/\zeta$. Proof sketch: $\bar G$ contains $K_\alpha$ plus isolated vertices as a spanning subgraph. A helper said this one was false, and that was wrong.
