# Degree-ratio Sombor index: the path is the minimum (not the cycle) and the star is the maximum (tally #122)

Nov 26, 2026, 4:12 PM ET. Proofs, checked by computer. Nothing has been posted or submitted anywhere.

$$DRSO(G)=\sum_{uv\in E(G)}\sqrt{\Big(\frac{d_u}{d_v}\Big)^2+\Big(\frac{d_v}{d_u}\Big)^2}=\sum_{uv}\psi\!\Big(\frac{d_u}{d_v}\Big),\qquad \psi(r)=\sqrt{r^2+r^{-2}}.$$

## Sources

- Nyauli–Buragohain, "Geometric approach to degree-based topological indices: degree-ratio Sombor indices of graphs", MATCH 97(1) (2027) 135–164.
  - **Theorem 6:** for a simple connected graph $G$ and $n\ge3$, $DRSO(C_n)\le DRSO(G)\le DRSO(S_n)$, with equality iff $G\cong C_n$, respectively $G\cong S_n$.
  - **Lemma 1:** $DRSO(P_n)=\sqrt{17}+(n-3)\sqrt2$ and $DRSO(C_n)=\sqrt2\,n$.
- Gutman–Redžepović–Buragohain–Nyauli, "Comparing degree-ratio Sombor and Sombor indices", MATCH 97(1) (2027) 165–174, Section 1: "At the present moment, the graph with maximal DRSO-value is not known, but it certainly is not $K_n$, since $DRSO(S_n)>DRSO(K_n)$ for $n\ge4$".

The wording above was read through a fetch tool from the two PDFs; check it against the PDFs before quoting.

## Results

**Theorem A (minimum).** For every connected graph $G$ on $n\ge3$ vertices, $DRSO(G)\ge DRSO(P_n)=\sqrt{17}+(n-3)\sqrt2$, with equality only for $P_n$.

Since $\sqrt{17}<3\sqrt2$, we get $DRSO(P_n)<\sqrt2\,n=DRSO(C_n)$. So the lower bound in Theorem 6 is false for every $n\ge3$, and its own Lemma 1 already shows it. The proof's step, that the minimum is reached by regular graphs, ignores that trees have fewer edges.

*Proof.* By AM–GM, $\psi(r)\ge\sqrt2$, with equality iff $r=1$.

- If $G$ has a cycle, then $m\ge n$ and $DRSO(G)\ge\sqrt2\,n>\sqrt{17}+(n-3)\sqrt2$.
- If $G$ is a tree with $\ell\ge2$ leaves: $\psi$ increases on $[1,\infty)$, so each leaf edge gives at least $\psi(2)=\sqrt{17}/2>\sqrt2$, and every other edge gives at least $\sqrt2$. Hence $DRSO(G)\ge\ell\sqrt{17}/2+(n-1-\ell)\sqrt2\ge\sqrt{17}+(n-3)\sqrt2$. Equality forces $\ell=2$, so $G=P_n$. ∎

**Theorem B (maximum).** For every connected graph $G$ on $n\ge4$ vertices, $DRSO(G)\le DRSO(S_n)=\sqrt{(n-1)^4+1}$, with equality only for $S_n$. At $n=3$ the maximum is $K_3$, since $3\sqrt2>\sqrt{17}$.

This answers the question that Gutman et al. leave open. Theorem 6's upper bound is true for $n\ge4$, but false at $n=3$. Its printed proof has a gap: it inducts on trees, then claims that adding edges lowers DRSO, but an added edge changes the old edge terms.

*Proof.* Set $D=n-1$ and $g(r)=\psi(r)-r=\frac{1}{r^2(\psi(r)+r)}$. On $[1,\infty)$, $g$ is positive and decreasing, with $g(1)=\sqrt2-1$.

*Setup.* Order the vertices by nondecreasing degree. Let $z$ be the last vertex, of degree $\Delta$. Orient each edge $e$ from its earlier end $w$ to its later end $u$, so that $r_e=d_u/d_w\ge1$ and the term of $e$ is $r_e+g(r_e)$.

*An identity.* Let $N^+(w)$ be the later neighbours of $w$, with $c_w=|N^+(w)|$, and let $R=\sum_e r_e$. Then
$$D(n-1)-R=\sum_{w\ne z}\Big[\sum_{u\in N^+(w)}\frac{D-d_u}{d_w}+\frac{D\,(d_w-c_w)}{d_w}\Big]=\sum_e s_e,\qquad s_e=\frac{D-d_u}{d_w}+[u\ne z]\,\frac{D}{d_u},$$
since the second bracket term sums $D/d_w$ over the edges that enter $w$ from earlier vertices. Hence
$$DRSO(G)=D^2-\sum_e\big(s_e-g(r_e)\big),\qquad DRSO(S_n)=D^2+D\,g(D).$$
It remains to show that $\sum_e(s_e-g_e)>-D\,g(D)$ for $G\not\cong S_n$.

*Two kinds of edge.*

- **(a) Edges that miss $z$.** Here $s_e-g_e\ge D/d_u-(\sqrt2-1)\ge2-\sqrt2>0.58$. Give $0.29$ to each end.
- **(b) Edges $wz$.** For each neighbour $w$ of $z$, let $A_w=(D-\Delta)/d_w-g(\Delta/d_w)+0.29(d_w-1)$. The other $d_w-1$ edges at $w$ are of kind (a), so $\sum_e(s_e-g_e)\ge\sum_{w\sim z}A_w$.

*Case $\Delta<D$.* Every $A_w$ is positive:

- $d_w=1$: $A_w\ge1-(\sqrt2-1)>0$.
- $d_w=2$: $A_w\ge\tfrac12-(\sqrt2-1)+0.29>0$.
- $d_w\ge3$: $A_w\ge0.58-(\sqrt2-1)>0$.

So the sum is positive.

*Case $\Delta=D$.*

- A leaf $w$ gives $A_w=-g(D)$.
- A $w$ of degree 2 gives $A_w\ge0.29-g(3/2)>0.29-0.1415>0$, using $D\ge3$.
- A $w$ of degree $k\ge3$ gives $A_w\ge0.58-(\sqrt2-1)>0$.

If $G\ne S_n$, at least one neighbour of $z$ is not a leaf, so there are at most $D-1$ leaves and
$$\sum_e(s_e-g_e)>-(D-1)\,g(D)\ge-D\,g(D).$$ ∎

## Computer checks

- **All connected graphs on $3\le n\le10$** (11,989,762 graphs, 11,716,571 of them at $n=10$; `code/dr.c` on `geng -c`): the minimum is $P_n$ and is unique; the maximum is $S_n$ and is unique for $n\ge4$ ($K_3$ at $n=3$). See `results/dr_n3_9.txt` and `results/dr_n10.txt`.
- **Second code path, $n\le8$** (`code/proofcheck.py`, networkx): the same extremes, and the identity $DRSO=D^2-\sum_e(s_e-g_e)$ holds on every graph. The smallest surplus of a kind (a) edge is exactly $2-\sqrt2$. See `results/networkx_check_n3_8.txt`.
- **5,504 random connected graphs, $10\le n\le60$** (`code/rnd.py`): random $G(n,p)$, random trees, stars with extra edges, and split graphs $K_k\vee\overline{K_{n-k}}$ with extra edges. The identity always holds, no graph goes below $P_n$, and the largest non-star value is $0.983\,DRSO(S_n)$. See `results/random_n10_60.txt`.
- The same scan also records the forgotten variant $FDRSO$ (minimum $C_n$, maximum $S_n$, for $n\le10$) and $SDD$ (maximum $K_n$). None of these was claimed in either paper.
