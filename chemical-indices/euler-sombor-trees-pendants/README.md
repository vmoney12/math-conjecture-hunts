# Minimum Euler–Sombor index of trees with $k$ pendant vertices (2026 survey, Problem 3.1.1)

Nov 26, 2026, about 1:45 AM ET; case (B) added about 2:05 AM ET. Nothing has been posted or submitted anywhere.

**Status: open in print.**
- The 2026 Euler–Sombor survey (Problem 3.1.1) poses it for $\lfloor (n+2)/3\rfloor < k \le n-2$.
- Su–Deng (MATCH 95 (2026) 179–192, Thm 4(i)) settled only $3\le k\le (n+2)/3$. The paper poses nothing about larger $k$ and does not describe extremal trees as "balanced".
- Das–Bera (MATCH 95 (2026) 901–918, concluding remarks) list the minimum EUS with fixed order and pendant count as open.

## Summary

1. **A closed formula** $B(n,k)$, with internal degrees as equal as possible, gives the exact minimum for **every tree on $n\le 24$ vertices and every $k$**. That is 63,242,161 trees at $n=10$–$24$, plus $n\le 9$.
2. **Proved here:** $\min \mathrm{EUS}=B(n,k)$ for **every** $n$ and $k$ in degree bands $D=2,\dots,14$, that is for all $k<(13n+2)/14$ (with $p=n-k\ge2$), and also on the lower part of band 15. The extremal trees are characterised.
   - Theorem 1 covers the upper part of each band (case (A)). For $D=2$ this is the whole middle range $(n+2)/3\le k\le (n+2)/2$, with a short hand proof; for $D=3,\dots,14$ it is a computer-checked local certificate.
   - Theorem 2 covers the lower part of each band (case (B)) for $D=2,\dots,15$, with a simpler certificate (one inequality per vertex, finitely many cases). For $D=2$ it reproves Su–Deng.
   - $p=2$ (double stars) is a one-line convexity argument.
3. **The balanced pattern is not the answer in general.** At $n=269$, $k=251$ (band $D=15$), a tree with a leaf-free hub of degree 17 beats $B$:
   $$4573.787704270695\ldots < 4573.795780779320\ldots = B(269,251).$$
   This was checked to 60 digits and by a second code path. The certificate fails at $D=15$ for exactly this reason. So for large $n$ the minimisers are not degree-balanced, and Problem 3.1.1 needs a different answer there.

## Notation

$T$ is a tree with $n$ vertices and $k$ leaves; $p=n-k$ is the number of internal vertices, and $T'$ is the tree they span.

- Degree excess: $\sum_{v\ \text{internal}}(d_v-2)=k-2$.
- Balanced degrees: $D=2+\lfloor (k-2)/p\rfloor$ and $r=(k-2)\bmod p$. There are $n_{hi}=r$ internal vertices of degree $D+1$ and $n_{lo}=p-r$ of degree $D$.
- $f(a,b)=\sqrt{a^2+ab+b^2}$.

**The balanced formula $B(n,k)$** has three cases.

(A) $r\ge1$ and $n_{lo}\le (D-1)r+2$. Each degree-$D$ vertex carries $D-1$ leaves and hangs on a degree-$(D+1)$ vertex; the degree-$(D+1)$ vertices form a subtree.
$$B=n_{lo}(D-1)f(1,D)+\big(k-n_{lo}(D-1)\big)f(1,D+1)+n_{lo}f(D,D+1)+(r-1)f(D+1,D+1).$$

(B) $r\ge1$ and $n_{lo}>(D-1)r+2$. All leaves sit on degree-$D$ vertices.
$$B=k\,f(1,D)+\big((D-1)r+2\big)f(D,D+1)+(r-1)f(D+1,D+1)+(p-rD-2)f(D,D).$$

(eq) $r=0$:
$$B=k\,f(1,D)+(p-1)f(D,D).$$

**Special cases:**
- $D=2$, case (B) is exactly Su–Deng's formula $k\sqrt7+k\sqrt{19}+(k-3)\sqrt{27}+(n-3k+2)\sqrt{12}$.
- $D=2$, case (A) is the middle range $(n+2)/3\le k\le (n+2)/2$, with $n_2=n-2k+2$:
$$\min\mathrm{EUS}=n_2(\sqrt7+\sqrt{19})+(k-n_2)\sqrt{13}+(k-3)\sqrt{27}.$$

**Band $D$, case (A)**, in terms of $n$ and $k$:
$$\frac{(D-1)^2n+2(D-1)}{D^2-D+1}\le k<\frac{(D-1)n+2}{D}.$$
- For $D=2$ this is $\tfrac{n+2}{3}\le k<\tfrac{n+2}{2}$.
- For $D=3$ it is $\tfrac{4n+4}{7}\le k<\tfrac{2n+2}{3}$.
- The right end $k=((D-1)n+2)/D$ is case (eq) with all internal degrees $D$. It is covered by band $D-1$'s certificate.

## Theorem 1 (case (A), proved here)

Let $2\le D\le 14$ and $p=n-k\ge3$, with $(n,k)$ in case (A) of band $D$ (or in case (eq) with $D\le15$).
- Every tree with $n$ vertices and $k$ leaves has $\mathrm{EUS}(T)\ge B(n,k)$.
- Equality holds exactly when:
  - all internal degrees are $D$ or $D+1$;
  - every internal vertex of degree $D$ has exactly one internal neighbour, and that neighbour has degree $D+1$;
  - so every degree-$D$ vertex has $D-1$ leaves.

(For $p\le 2$ the trees are stars and double stars; see the $p=2$ paragraph under Theorem 2.)

### Proof

**Step 1 (decomposition).** Write $f(a,b)=\tfrac{\sqrt3}{2}(a+b)+\delta(a,b)$, where
$$\delta(a,b)=\frac{(a-b)^2}{4\big(f(a,b)+\frac{\sqrt3}{2}(a+b)\big)}\ge0,$$
with $\delta(a,b)=0$ iff $a=b$. Put $\varphi(d)=\delta(1,d)$; it is increasing and convex. Summing over edges, with $\ell_v$ the number of leaves at $v$,
$$\mathrm{EUS}(T)=\tfrac{\sqrt3}{2}k+\sum_{v\ \text{internal}}\Big[\tfrac{\sqrt3}{2}d_v^2+\ell_v\varphi(d_v)\Big]+\sum_{uv\in E(T')}\delta(d_u,d_v).$$

**Step 2 (groups).** Call an internal vertex a *T′-leaf* if it has one internal neighbour, and a *centre* otherwise ($t_v\ge2$ internal neighbours).
- Since $p\ge3$, no edge of $T'$ joins two T′-leaves, so each T′-leaf hangs on a unique centre.
- Each T′-leaf $u$ (degree $d$, with $d-1$ leaves) keeps the $\delta(d,e)$ of its one internal edge, where $e$ is its centre's degree.
- The $\delta$ of centre–centre edges is dropped, since it is $\ge0$.
- A group is a centre together with its $j$ T′-leaves. Here $j\le t-1$, except $j=t$ when $T'$ is a star.

**Step 3 (linear form).** Take $\gamma=\varphi(D+1)$ and pick $\alpha,\beta$ so that $\alpha+\beta(d-2)+\gamma\ell$ is tight on the two vertex types of the case-(A) tree:
- a degree-$(D+1)$ vertex with any number of leaves: $\alpha+\beta(D-1)=\tfrac{\sqrt3}{2}(D+1)^2$;
- a degree-$D$ T′-leaf on a degree-$(D+1)$ centre: $\alpha+\beta(D-2)+\gamma(D-1)=\tfrac{\sqrt3}{2}D^2+(D-1)\varphi(D)+\delta(D,D+1)$.

Suppose every group satisfies
$$\text{cost}\ \ge \sum_{v\in\text{group}}\big[\alpha+\beta(d_v-2)+\gamma\ell_v\big].$$
Summing over the groups gives
$$\mathrm{EUS}(T)\ge\tfrac{\sqrt3}{2}k+\alpha p+\beta(k-2)+\gamma k,$$
and this equals $B(n,k)$ in case (A). That identity was checked for all 37,202 case-(A) pairs with $n<400$ and $D\le14$. The case-(A) tree attains the bound.

**Step 4 (the group inequalities).** For a centre of degree $e$ with $t$ internal neighbours, the worst group is $j=t-1$ (or $t$) T′-leaves, each of the degree $d$ that minimises
$$s(d,e)=\tfrac{\sqrt3}{2}d^2+(d-1)\varphi(d)+\delta(d,e)-\alpha-\beta(d-2)-\gamma(d-1).$$
`code/lpcert.py` checks every $2\le t\le e<120$ and $2\le d<120$ in 50-digit arithmetic. The output is in `results/certificate_D2-16.txt`.
- **$D=2,\dots,14$: no group has negative slack.**
- The tight groups are exactly the centres of degree $D+1$, with T′-leaves of degree $D$ or $D+1$. Every other leaf type next to a degree-$(D+1)$ centre has slack $\ge2.0$.
- The smallest positive group slack is 0.0075 for $D=2$ and 0.017 for $D=14$.
- **Tail:** for $e\ge D+1$, $\varphi(e)\ge\gamma$, so the centre's slack is at least $\tfrac{\sqrt3}{2}e^2-\alpha-\beta(e-2)$, and every $s(d,e)\ge c_0$ for a constant $c_0\ge-0.029$. This is positive from $e=D+2$ (from $e=17$ when $D=14$), well inside the checked range. Equality forces every group to be tight, which gives the characterisation.
- **$D=15$:** the inequality fails for a leaf-free centre of degree $D+2=17$ (slack $-0.118$).

**$D=2$ by hand.** The constants are
$$\gamma=\sqrt{13}-2\sqrt3,\qquad \alpha=2\sqrt3+\varphi(2)+\delta(2,3)-\gamma\approx3.3991,\qquad \beta=\tfrac{9\sqrt3}{2}-\alpha.$$
The vertex types and their slacks:
- A degree-2 vertex with no leaves costs $2\sqrt3>\alpha$ (margin 0.065).
- A degree-2 T′-leaf on a degree-2 centre has deficit $\delta(2,3)$. Its centre has no leaves, and pairing the two leaves margin 0.036.
- A degree-2 T′-leaf on a centre of degree $\ge3$ pays $\delta(2,e)\ge\delta(2,3)$, so it is tight or better.
- A vertex of degree $d\ge4$ has slack at least $\tfrac{\sqrt3}{2}d^2-\alpha-\beta(d-2)$, which is $1.667$ at $d=4$ and increasing.

## Theorem 2 (case (B), proved here)

Let $2\le D\le15$, $p=n-k\ge2$, $r\ge1$ and $n_{lo}\ge(D-1)r+2$ (case (B), boundary included). Then every tree with $n$ vertices and $k$ leaves has $\mathrm{EUS}(T)\ge B(n,k)$, with equality exactly when:
- all internal degrees are $D$ or $D+1$;
- no degree-$(D+1)$ vertex has a leaf;
- the degree-$(D+1)$ vertices induce a connected subtree of $T'$.

(Then the $r$ vertices of degree $D+1$ have $(D-1)r+2$ neighbours of degree $D$, which is why case (B) needs $n_{lo}\ge(D-1)r+2$.)

### Proof

Use the decomposition of Step 1 of Theorem 1. Call an internal vertex *high* if $d_v\ge D+1$ and *low* otherwise. Since $\sum_v(d_v-2)=k-2=p(D-2)+r$ with $r\ge1$, at least one vertex is high.

**Split of the edge terms.** For a $T'$-edge between a high and a low vertex, give all of $\delta$ to the high end; for any other $T'$-edge, give half to each end. Let $\delta_1=\delta(D,D+1)$ and
$$\gamma=\varphi(D),\quad \lambda=2\delta_1,\quad \beta=\tfrac{\sqrt3}{2}(2D+1)+(D-1)\delta_1,\quad \alpha=\tfrac{\sqrt3}{2}D^2-\beta(D-2).$$

**Vertex inequalities.** With $t_v=d_v-\ell_v\ge1$ internal neighbours:
- low $v$: $\tfrac{\sqrt3}{2}d^2+\ell\varphi(d)+(\text{its share of }\delta)\ \ge\ \alpha+\beta(d-2)+\gamma\ell$;
- high $v$: $\tfrac{\sqrt3}{2}d^2+\ell\varphi(d)+(\text{its share of }\delta)\ \ge\ \alpha+\beta(d-2)+\gamma\ell+\lambda-\tfrac{\lambda}{2}\cdot\#\{\text{high neighbours}\}$.

Summing, and using that the high vertices induce a forest in $T'$ (so $\#\text{high}-e_{\text{high}}\ge1$),
$$\mathrm{EUS}(T)\ \ge\ \tfrac{\sqrt3}{2}k+\alpha p+\beta(k-2)+\gamma k+\lambda,$$
and this equals $B(n,k)$ in case (B) (checked for all 35,078 case-(B) pairs with $n<400$, $D\le15$; it never exceeds $B$ elsewhere).

**Checking the vertex inequalities.** Each share of $\delta$ is $\ge0$, so for a low vertex it is enough that
$$S(d,\ell)=\tfrac{\sqrt3}{2}d^2+\ell\varphi(d)-\alpha-\beta(d-2)-\gamma\ell\ge0\qquad(2\le d\le D,\ 0\le\ell\le d-1).$$
For a high vertex, each internal neighbour gives at least $\delta_1$: a low neighbour gives $\delta(d,d_u)\ge\delta(D+1,D)$, and a high neighbour gives $\delta(d,d_u)/2+\lambda/2\ge\delta_1$. So it is enough that
$$H(d,\ell)=\tfrac{\sqrt3}{2}d^2+\ell\varphi(d)+(d-\ell)\delta_1-\alpha-\beta(d-2)-\gamma\ell-\lambda\ge0\qquad(d\ge D+1).$$
$H$ is increasing in $\ell$ (slope $\varphi(d)-\varphi(D)-\delta_1>0$) and, at $\ell=0$, a convex quadratic in $d$ that vanishes at $d=D+1$ with positive slope there, so only finitely many cases matter. `code/regB.py` checks all of them in 50-digit arithmetic (`results/certificate_caseB_D3-17.txt`, plus $D=2$):
- **$D=2,\dots,15$: no negative slack.** Tight cases: low vertices of degree $D$ (any $\ell$), and high vertices of degree $D+1$ with $\ell=0$. Every other case has slack at least $0.065$.
- **$D=16$:** fails at a low vertex of degree 15 with 14 leaves ($-0.058$).

Equality forces every vertex inequality and $\#\text{high}-e_{\text{high}}=1$ to be tight, which gives the characterisation. (A low vertex of degree $D$ next to a low vertex of another degree, or a high vertex next to anything but degree $D$ or $D+1$, has strict slack.)

**Cross-checks** (`code/regB_cmp.py`, `results/caseB_bound_checks.txt`): the bound is below the exhaustive minimum for every tree with $n\le24$ and is attained in all 74 case-(B) and boundary cases; it is below the exact DP minimum in all 464 cases with $p\le9$, $k\le200$.

**$p=2$.** A double star with centre degrees $a+b=k+2$ has $\mathrm{EUS}=g(a)+g(b)+f(a,b)$ with $g(a)=(a-1)f(1,a)$ convex and $f(a,k+2-a)=\sqrt{(a-\tfrac{k+2}{2})^2+\tfrac34(k+2)^2}$ convex and symmetric, so the balanced double star is optimal (also checked directly for $k\le20{,}000$).

## Where the balanced pattern breaks

**Example:** $n=269$, $k=251$, so $p=18$ and band $D=15$ with $n_{lo}=3$, $n_{hi}=15$. Balanced tree: 15 internal vertices of degree 16 and 3 of degree 15.

The tree that beats it:
- a hub of degree 17 with no leaves;
- 13 neighbours of degree 16, with 15 leaves each;
- 4 neighbours of degree 15, with 14 leaves each.

Its degrees are less balanced, so $M_1$ is larger by 2 (cost $\sqrt3$). But 14 leaves move from degree-16 to degree-15 vertices, saving $14(\varphi(16)-\varphi(15))\approx1.855$, and the net change is $-0.0081$.

Heuristically, in this decomposition a vertex with many leaves "wants" a degree about $1.077\times$ that of a leaf-free one once degrees are large. So balanced degrees stop being optimal once $D\ge15$ and $p\ge D+3$.

**Verification of the example:**
- `code/star_exact.py` builds both trees explicitly and checks that they are trees with 269 vertices and 251 leaves.
- It sums EUS in 60-digit arithmetic: the hub tree is lower by $0.008076508625647\ldots$ (`results/star_269_exact.txt`).
- networkx on the saved edge list (`results/star_269.edges`) gives the same 4573.787704270695.

**Search:** `code/star_search.py` searched star-shaped internal trees for $p\le60$. The first beat is at $p=18$, $n=269$; there are 40,367 beats overall. The smallest $n$ where $B$ fails is unknown. It is above 24, and no failure exists with $p\le 9$, $k\le200$.

## Exhaustive checks

- **All trees, $n=5$–$24$, every $k$:** the minimum (computed in `code/tk.c`, fed by nauty `gentreeg | copyg -g`) equals $B(n,k)$ in all 210 cases with $3\le k\le n-2$, including case (B) ranges that are not proved here. Files: `results/tk_*.txt` and `results/formula_vs_exhaustive.txt`.
- **All trees with $p\le9$ internal vertices and $k\le200$:** an exact tree DP over the internal tree (`code/tdp.c`, results `results/big_p*.txt` and `dp_p*.txt`) gives 792 values, all equal to $B$. The DP's small cases agree with `tk.c`.
- `code/deg.py` lists the degree sequences and edge counts of the minimisers.

## Still open

- Case (A) of band $D=15$ and all of bands $D\ge16$ (trees with more than about $13/14$ of their vertices being leaves). The true minimisers are unknown there; they are not balanced in general, as the example shows.
