# Cograph eccentricity spectra (Manna–Mandal–Tura survey, arXiv 2611.06981): Open Problem 14.3(b) answered for cographs

Worked out Nov 26 2026, about 22:05–22:20 UTC. Not posted anywhere. Literature check was light (below). This is a short answer to a one-month-old survey question, so it is a minor result.

## The problem

Survey Open Problem 14.3, as the fetch tool summarised it (not a verbatim quote): "(a) Characterize connected cographs determined by their eccentricity spectrum. (b) Determine the sharp eigenvalue-free interval on the negative side, between $-1-\sqrt2$ and $-2$, for cographs and C-graphs." The background is Ashokan–Chithra (arXiv 2509.16657), Corollary 4.3: an m-even C-graph $C(\alpha_1,\dots,\alpha_{2k})$ with $k \ge 2$ and $\alpha_{2k} \ge 2$ has no eccentricity eigenvalue in $(-1-\sqrt2,-2) \cup (-2,0)$.

**Two definitions are in use.** For a connected graph with eccentricities $e(\cdot)$, the eccentricity matrix keeps $d(u,v)$ and zeroes the rest when
- **standard** (Wang et al.; Ashokan–Chithra): $d(u,v) = \min\{e(u),e(v)\}$;
- **survey** (2611.06981, quoted verbatim by the fetch tool): $d(u,v) = \max\{e(u),e(v)\}$, "equivalently, when it is the largest entry of both its row and its column".

For a connected cograph (diameter at most 2) with $t$ dominating vertices and $G = K_t \vee G'$, the survey's definition gives its Theorem 7.1, $\varepsilon(G) = (J_t - I_t) \oplus 2A(\overline{G'})$. Under the standard definition that decomposition is false (dominating vertices keep their 1-entries to everything; $P_3$ has standard eccentricity eigenvalue $1-\sqrt3$). The survey's Theorem 7.3 cites Ashokan–Chithra, who use the standard one, so the survey mixes the two. Both are treated below.

## Results

Let $G_m = K_1 \vee (K_1 \cup mK_2)$ on $n = 2m+2$ vertices (the same graph as in `../cograph-survey/`).

**1. Cographs, standard definition: no interval $(-2-\varepsilon,-2)$ is eigenvalue-free.**
$$\det\big(xI - \varepsilon(G_m)\big) = x^m (x+4)^{m-1}\, c_m(x), \qquad c_m(x) = x^3 - (4m-4)x^2 - (10m+1)x - (4m+4),$$
and for $m \ge 3$, $c_m$ has a root in $\left(-2-\tfrac2m,\,-2-\tfrac1m\right) \subset (-1-\sqrt2,-2)$. Examples: $-2.336594$ ($m = 3$, 8 vertices), $-2.253870$ ($m = 4$), $-2.101244$ ($m = 10$), $-2.010016$ ($m = 100$).

A faster family: $E_p = K_{4p-1} \vee \overline{K_2 \cup K_{2,2,\dots,2}}$ ($p$ parts of size 2, $n = 6p+1$) has a standard eccentricity eigenvalue in $(-2-1/p^2,\,-2)$, the root of $L^3 - (8p-4)L^2 + (8p^2-14p-2)L + (16p^2+4p-8)$, and the distance to $-2$ is about $1/(2p^2) \approx 18/n^2$ (`eccacc_out.txt`).

**2. Cographs, survey definition: the same.** For $t \ge 1$, $p \ge 1$,
$$\det\big(xI - \varepsilon(K_t \vee (K_1 \cup pK_2))\big) = (x-t+1)(x+1)^{t-1}\, x^p (x+4)^{p-1}\,\big(x^2 - (4p-4)x - 8p\big),$$
so $\mu_p = 2(p-1) - 2\sqrt{p^2+1} = -2 - \tfrac1p + O(p^{-3})$ is an eigenvalue. It lies in $(-1-\sqrt2,-2)$ for every $p \ge 3$ ($-2.324555$ at $p = 3$) and increases to $-2$. The case $t = 1$ is $G_m$ again, so $G_m$ works under both definitions.

So for connected cographs the answer to 14.3(b) is that there is no eigenvalue-free interval ending at $-2$; eigenvalues accumulate at $-2$ from below under either definition. Small cases: under the standard definition the first cographs with an eigenvalue in $(-1-\sqrt2,-2)$ have 8 vertices (two graphs, one of them $G_3$); under the survey's, also 8 vertices (two graphs). Over all connected cographs to 12 vertices the window holds 851 (standard) and 456 (survey) distinct eigenvalues, and the largest uncovered piece is the one next to $-2$, which the families above close.

**3. C-graphs: $(-1-\sqrt2,-2)$ looks free and sharp at both ends (numerical).**
- Every m-even C-graph to 17 vertices (standard) and to 16 vertices (survey definition): no eccentricity eigenvalue in $(-1-\sqrt2,-2)$. Ashokan–Chithra Corollary 4.3 (standard) also checked with no violation to 16 vertices, under either reading of the first block. Their Table 1 rows are reproduced, except that the largest eigenvalue of $C(1,3,1,2)$ is $6.1723$, where the paper prints $6.123$.
- Right end: $-2$ is attained ($C(1,1,1,2)$ has standard eccentricity spectrum $\pm 2\sqrt2, \pm 2, 0$), so nothing to the right can be added.
- Left end, standard definition: for $C(1^{2k-1},2)$ the largest eigenvalue below $-1-\sqrt2$ is $-1-\sqrt2 - g$ with $g \cdot n^2 \approx 3.5$ ($n = 241$: $g = 6.07 \times 10^{-5}$). Numerical only.
- Left end, survey definition: the closest values come from the antiregular graphs $C(1^n)$: $-2.5427, -2.4789, -2.4535, -2.4407, -2.4333, -2.4287$ at $n = 6, 8, \dots, 16$. Under Theorem 7.1 these are twice adjacency eigenvalues of antiregular graphs, so the left end is the known threshold-graph interval $\big((-1-\sqrt2)/2, (-1+\sqrt2)/2\big)$ scaled by 2 (Aguilar–Lee–Piato–Schweitzer, arXiv 1807.07591; Ghorbani, arXiv 1807.10302; titles from a search, papers not read here). Not new.

So for C-graphs the interval asked about is, on this evidence, exactly $(-1-\sqrt2,-2)$, with $-2$ attained and $-1-\sqrt2$ a limit point. No proof of the left end under the standard definition was found.

## Proofs

**$G_m$, standard definition.** Label the centre $c$ (eccentricity 1), the isolated vertex $z$ and the edges $a_ib_i$ (eccentricity 2). An entry is kept iff $d = \min\{e,e\}$: every entry in row $c$ is 1 and kept; between two vertices of eccentricity 2, only distance-2 entries are kept. $e_{a_i} - e_{b_i}$ gives 0 ($m$ times), $(e_{a_i}+e_{b_i}) - (e_{a_j}+e_{b_j})$ gives $-4$ ($m-1$ times), and the partition $\{c\}, \{z\}, \{a_i,b_i\}$ is equitable with quotient
$$\begin{pmatrix} 0 & 1 & 2m \\ 1 & 0 & 4m \\ 1 & 2 & 4m-4 \end{pmatrix},$$
whose characteristic polynomial is $c_m$. The identity $c_m(-2-u) = 6 - (6m-5)u - (4m+2)u^2 - u^3$ gives $c_m(-2) = 6$, $c_m(-2-\tfrac1m) = (m^2-2m-1)/m^3 > 0$ for $m \ge 3$, and $c_m(-2-\tfrac2m) = -6 - \tfrac6m - \tfrac{8}{m^2} - \tfrac{8}{m^3} < 0$. Since $-2-\tfrac2m > -1-\sqrt2$ for $m \ge 5$ and the roots for $m = 3, 4$ are listed above, the root is in $(-1-\sqrt2,-2)$ for all $m \ge 3$. ∎

**$K_t \vee (K_1 \cup pK_2)$, survey definition.** By Theorem 7.1, $\varepsilon = (J_t - I_t) \oplus 2A(H)$ with $H = \overline{K_1 \cup pK_2} = K_1 \vee K_{2,\dots,2}$. The cocktail party graph has spectrum $2p-2, 0^{(p)}, (-2)^{(p-1)}$; joining $K_1$ replaces $2p-2$ by the roots of $\lambda^2 - (2p-2)\lambda - 2p$ (quotient $\begin{pmatrix}0 & 2p \\ 1 & 2p-2\end{pmatrix}$). Doubling gives the factor above. $\mu_p < -2$ iff $p < \sqrt{p^2+1}$; $\mu_p$ is increasing in $p$ (derivative $2 - 2p/\sqrt{p^2+1} > 0$), and $\mu_3 = 4 - 2\sqrt{10} > -1-\sqrt2$. ∎

**$E_p$.** The cubic is the quotient's characteristic polynomial on the partition (clique, the $K_2$, the cocktail part); with $c(L)$ that cubic, $c(-2) = 4$ and $c(-2-u) = 4 - (8p^2+18p-6)u - (8p+2)u^2 - u^3 < 0$ at $u = 1/p^2$. ∎

## Checks

- `eccexact.py`, `eccexact_out.txt`: sympy characteristic polynomials of $\varepsilon(G_m)$ (standard, $m \le 7$) and of $\varepsilon(K_t \vee (K_1 \cup pK_2))$ (survey, $t \le 3$, $p \le 5$) match the formulas; exact rational sign checks put the root of $c_m$ in $(-2-2/m,-2-1/m)$ for $m = 3..500$.
- `eccsei.py`, `eccsei_out.txt`: standard definition, every connected cograph to 12 vertices and every m-even C-graph to 17 (also Seidel spectra, see below).
- `eccmax.py`, `eccmax_out.txt`: survey definition, the same classes to 12 and 16 vertices.
- `eccgap.py`, `eccgap_out.txt`: all eigenvalues in the window over cographs to 12 vertices, both definitions.
- `ecc43.py`, `ecc43_out.txt`: Ashokan–Chithra Corollary 4.3 to 16 vertices. `eccacc.py`, `eccacc_out.txt`: the $E_p$ family, $p = 2..40$. `eccsharp.py`, `eccsharp_out.txt`: the C-graph left end and the 8-vertex examples with factored characteristic polynomials. `adjm1.py`, `adjm1_out.txt`: closest adjacency eigenvalue below $-1$ over connected cographs to 13 vertices ($K_1 \vee K_{2,\dots,2}$), used for the survey-definition family. `coglib.py`: cograph generator (canonical cotrees, counts match OEIS A000669).

## Held: Open Problem 14.5 (Seidel)

Survey summary: "Extend the interval $(-1,1)$ (Theorem 8.1) to C-graphs, in the manner of Theorem 3.17." In `eccsei_out.txt`, no connected cograph to 12 vertices has a Seidel eigenvalue in $(-1,1)$, and among m-even C-graphs to 17 vertices the eigenvalue closest to the interval from outside, other than $\pm1$, is $1.425931$, decreasing with $n$ ($1.4940, 1.4603, 1.4444, 1.4355, 1.4301$ at $n = 8, 10, \dots, 16$). This suggests $(-\sqrt2,\sqrt2) \setminus \{\pm1\}$ for C-graphs, matching Xiong–Hou's threshold-graph interval as the survey reports it. Not proved; part (a) of 14.3 (spectral determination) was not attempted.

## Literature check

Read through fetch tools: the survey 2611.06981 (definition, Theorem 7.1, the problem summary) and Ashokan–Chithra 2509.16657 (definition, Corollary 4.3, Table 1). A search confirmed the antiregular and threshold-graph papers named above by title only. Nothing found on eccentricity eigenvalues of cographs near $-2$, but the check was light.
