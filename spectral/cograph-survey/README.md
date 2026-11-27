# Cograph distance spectra (Manna–Mandal–Tura survey, arXiv 2611.06981): Open Problem 14.2 answered, Conjecture 10.10 (Mandal–Manna) false

Worked out Nov 26 2026, about 21:45–22:05 UTC. Not posted anywhere. Literature check (below) found nothing earlier, but it was not exhaustive; both sources are from October and November 2026.

## Sources

- P. Manna, S. Mandal, F. Tura, "The Spectral Theory of Cographs: A Survey, Organized by Graph Matrix", arXiv 2611.06981 (read through a fetch tool). Uses Theorem 6.4 (Lou–Lin: for a connected cograph and a distance eigenvalue $\lambda \ne -1,-2$, $m_G(\lambda) \le \nabla(G)$) and Theorem 6.5 (Lou–Lin: no distance eigenvalue in $(-2,-1)$).
  - **Open Problem 14.2.** (i) "Is there $\varepsilon > 0$ such that $(-2-\varepsilon,-2)$ contains no distance eigenvalue of any connected cograph?" (ii) "Characterize the connected cographs for which $m_G(\lambda) = \nabla(G)$ for some $\lambda \ne -1,-2$, and give an explicit infinite family attaining the bound of Theorem 6.4." The survey also reports that the multiplicity in Lou–Lin's own sharpness family is $k-1$ while $\nabla = k$.
  - **Conjecture 10.10** (attributed to Mandal–Manna; Open Problem 14.6 asks to prove or refute it). "For every connected C-graph G, every eigenvalue $\theta$ of $D^Q(G)$ that is not a local block eigenvalue has $\operatorname{mult}(\theta) \le \nabla(G)$."
- S. Mandal, P. Manna, "The Distance Laplacian and Distance Signless Laplacian Spectra of C-Graphs", arXiv 2610.08599 (dated Oct 7 2026; read through a fetch tool). Same statement as **Conjecture 5.5**, with $T^Q(G)$ the set of local eigenvalues.
  - C-graphs: $C(\alpha_1) = \overline{K_{\alpha_1}}$ and $C(\alpha_1,\dots,\alpha_i) = \overline{C(\alpha_1,\dots,\alpha_{i-1}) \cup K_{\alpha_i}}$. The standing assumption is $m$ even, where the representation is unique.
  - $D^Q = \mathrm{Tr} + D$. Local eigenvalues (Thm 4.1): $\mathrm{Tr}_i - 1$ for a clique block and $\mathrm{Tr}_i - 2$ for an independent block, each with multiplicity $\alpha_i - 1$, and only for blocks with $\alpha_i \ge 2$.
  - $\nabla(G)$: the Dilworth number, the minimum number of chains in the vicinal preorder $u \preceq v \iff N(u) \subseteq N[v]$ needed to cover $V$.

## Results

**1. Open Problem 14.2(i): no.** For $m \ge 1$ let $G_m = K_1 \vee (K_1 \cup mK_2)$, a connected cograph on $n = 2m+2$ vertices. Then
$$\det(xI - D(G_m)) = (x+1)^m (x+3)^{m-1}\, p_m(x), \qquad p_m(x) = x^3 - (4m-3)x^2 - (10m+1)x - (4m+3),$$
and $p_m$ has a root in $\left(-2-\tfrac{1}{2m},\,-2\right)$. So distance eigenvalues of connected cographs accumulate at $-2$ from below, and no $\varepsilon > 0$ works. Examples: $-2.3832$ ($m=1$), $-2.2223$ ($m=2$), $-2.1550$ ($m=3$; this is the 8-vertex example the survey itself quotes), $-2.0049916$ ($m=100$). Asymptotically the root is $-2 - \tfrac{1}{2m} + O(m^{-2})$.

**2. Open Problem 14.2(ii): an explicit family attaining the bound.** For $k \ge 2$ let $F_k(t,s) = K_t \vee (sK_1 \cup K_{2,2,\dots,2})$, with $k$ parts of size 2 in the cocktail-party graph. For $(t,s) \in \{(3,2),(4,1)\}$, $F_k$ is a connected cograph on $n = 2k+5$ vertices with $\nabla(F_k) = k$, and $0$ is a distance eigenvalue of multiplicity exactly $k$. Any other $(t,s)$ gives multiplicity $k - 1$. The characterization part of (ii) stays open; the small equality cases (`dil_out.txt`) also include eigenvalues $-3$ and $-2 \pm \sqrt2$, so the answer is not one family.

**3. Conjecture 10.10 (= Conjecture 5.5 of 2610.08599): false.** The antiregular graph $H_8 = C(1,1,1,1,1,1,1,1)$ (degrees $1,2,3,4,4,5,6,7$; $m = 8$ even; connected; threshold, so $\nabla = 1$; no block has $\alpha_i \ge 2$, so there are no local eigenvalues) has
$$\det(xI - D^Q(H_8)) = (x-9)(x-8)^2\,(x^5 - 55x^4 + 1139x^3 - 11261x^2 + 53580x - 98676),$$
so $\theta = 8$ has multiplicity $2 > \nabla = 1$. It is not an artefact of all $\alpha_i = 1$: $C(r, 1^{2r+5})$ ($n = 3r+5$, $m = 2r+6$ even, $\nabla = 1$) has $D^Q$ eigenvalue $4r+4$ of multiplicity exactly 2 while its only local eigenvalue is $4r+5$, checked exactly for $r = 1,\dots,8$ ($n$ up to 29).

Over every composition with $n \le 16$, the conjecture fails exactly at $n = 8, 11, 14$ when $m$ is even; every failure has $\nabla = 1$. (If odd $m$ is allowed as written, $C(1^5)$ on 5 vertices also fails, with eigenvalue 4 of multiplicity 2; its even-$m$ form has 4 as a local eigenvalue.) The paper's own Example 5.4, $C(1,3,1,2)$ with eigenvalue 8 of multiplicity $2 = \nabla$, is reproduced exactly.

## Proofs

**$G_m$.** Label the centre $c$, the isolated vertex $z$ and the edges $a_ib_i$. The diameter is 2. $e_{a_i} - e_{b_i}$ gives eigenvalue $-1$ ($m$ times), and $(e_{a_i}+e_{b_i}) - (e_{a_j}+e_{b_j})$ gives $-3$ ($m-1$ times). The partition $\{c\}, \{z\}, \{a_i, b_i\}$ is equitable for $D$ with quotient
$$B = \begin{pmatrix} 0 & 1 & 2m \\ 1 & 0 & 4m \\ 1 & 2 & 4m-3 \end{pmatrix},$$
which has trace $4m-3$, principal $2\times2$ minors summing to $-10m-1$, and determinant $4m+3$. So its characteristic polynomial is $p_m$, and the dimensions add to $2m+2$. Then $p_m(-2) = 3 > 0$, and
$$p_m\!\left(-2-\tfrac1{2m}\right) = -\tfrac{1}{2m} - \tfrac{3}{4m^2} - \tfrac{1}{8m^3} < 0,$$
from the identity $p_m(-2-t) = -t^3 - (4m+3)t^2 - (6m-1)t + 3$. ∎

**$F_k(t,s)$.** Write $S$ for the $s$ isolated vertices and $\{u_i,v_i\}$ for the cocktail pairs. The diameter is 2: pairs, $S$–$S$ and $S$–cocktail are at distance 2, everything else at distance 1.
- $e_{u_i} - e_{v_i}$ gives $-2$ ($k$ times). Differences inside $K_t$ give $-1$; differences inside $S$ give $-2$.
- $(e_{u_i}+e_{v_i}) - (e_{u_j}+e_{v_j})$ gives **0**, $k-1$ times: row $u_i$ is $(0 + 2) - (1 + 1) = 0$.
- The quotient on $K_t, S$, cocktail is $\begin{pmatrix} t-1 & s & 2k\\ t & 2(s-1) & 4k \\ t & 2s & 2k\end{pmatrix}$, with determinant $2k\,(2 - s(t-2))$. It vanishes iff $s(t-2) = 2$, so iff $(t,s) \in \{(3,2),(4,1)\}$, and then $0$ has multiplicity at least $k$.
- Dilworth number: each pair $u_i, v_i$ is one class of the preorder ($N(u_i) \subseteq N[v_i]$ and back). Different pairs are incomparable ($v_j \in N(u_i) \setminus N[u_j]$), so $\nabla \ge k$. $S$ lies below and $K_t$ above everything, so the chains $S \cup \{u_1,v_1\} \cup K_t, \{u_2,v_2\}, \dots, \{u_k,v_k\}$ cover $V$ and $\nabla = k$.
- Theorem 6.4 then caps the multiplicity at $k$, so it is exactly $k$. ∎

**$H_8$.** The exact characteristic polynomial above (sympy, integer matrix). For $C(r,1^{2r+5})$: sympy rank of $D^Q - (4r+4)I$ equals $n - 2$, and the twin vector of the size-$r$ clique block gives the local value $4r+5$. No general-$r$ proof was written; the 8-vertex case is enough to refute the conjecture.

## Checks

- `cog.py`, `cog_out.txt`: every connected cograph on 4–13 vertices (canonical cotrees; counts match OEIS A000669, e.g. 68,954 at $n = 13$). The closest distance eigenvalue below $-2$ is attained by $G_m$ (even $n$) or a $K_2$-join variant (odd $n$), and it moves towards $-2$ as $n$ grows.
- `fam.py`, `fam_out.txt`: the factorisation of $\det(xI - D(G_m))$ checked symbolically for $m \le 6$; the root interval checked for $m = 1..100$.
- `dil.py`, `dilw.py`, `dil_out.txt`: Lou–Lin's bound $m_G(\lambda) \le \nabla$ ($\lambda \ne -1,-2$) holds on every connected cograph to 12 vertices; equality cases with $\nabla \ge 2$ are listed (2, 6, 10, 23 at $n = 9..12$).
- `fam2.py`, `fam2_out.txt`: $F_k(t,s)$ for $k = 2..6, 8$ and several $(t,s)$: equality exactly for $(3,2)$ and $(4,1)$.
- `cg.py`, `cg_out.txt`, `cgv.py`: every composition $\alpha$ with $n \le 16$ (32,767 at $n = 16$), $D^Q$ spectra, local values from the actual twin vectors, and $\nabla$ from the preorder. The output lists the violations of Conjecture 10.10.
- `cgexact.py`, `cgexact_out.txt`: exact multiplicities for $C(r,1^{2r+5})$, $r \le 8$, and the $H_8$ characteristic polynomial.

## Literature check

Read: the survey 2611.06981 (both problems listed as open; it quotes the $-2.155$ eigenvalue of $G_3$ but not the family) and 2610.08599 (the conjecture, its definitions and its examples; it never mentions threshold or antiregular graphs). Abstracts: 2509.16657 (eccentricity matrix of C-graphs, not distance) and 2602.07282 (minimum number of distinct eigenvalues). Not read: Lou–Lin's paper itself, and 1803.00246 and 1801.08972 (adjacency Dilworth bounds). Both questions are about a month old, so novelty is likely but unconfirmed.

## Novelty note (Nov 26, ~23:05 UTC)

A web search returned a GitHub issue title, "Open problem (preregistration): refute Mandal–Manna Conjecture 5.5 (arXiv:2610.08599): an infinite family with nonlocal DQ multiplicity at least two and Dilworth number one" (the-omega-institute, issue 23915). Only the title was seen; the page was not opened. It suggests someone else is working on, or has, a refutation of the same kind as ours, so the Conjecture 10.10 result should not be treated as new without checking.
