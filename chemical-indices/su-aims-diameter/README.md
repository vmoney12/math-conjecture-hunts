# Su (AIMS Math 2026) Theorem 4.3 is false for the fourth Sombor index: the claimed maximum unicyclic graph with diameter 3 is beaten for every n ≥ 13

Nov 26 2026, about 3:08 AM ET. Computer-checked, with an exact symbolic argument for every n ≥ 13. Not posted anywhere.

## The paper

Z. Su, *Maximal bond incident degree index for trees and unicyclic graphs with fixed diameter*, AIMS Mathematics 11(2) (2026) 4985–5005, doi 10.3934/math.2026204 (received Dec 22 2025, published Feb 27 2026).

For $\mathrm{BID}_f(G)=\sum_{uv\in E}f(d_u,d_v)$:

- Theorem 3.2: for unicyclic $G$ with $n\ge5$ vertices and diameter 3, if (i) $f$ is strictly increasing in $x$, (ii) $f(x+1,y-1)>f(x,y)$ for $x\ge y$, (iii) $f(1,x)$, $f(2,x)$ are strictly convex, then $\mathrm{BID}_f(G)\le\mathrm{BID}_f(C^*_n)=(n-4)f(1,n-2)+f(2,n-2)+f(3,n-2)+f(2,3)+f(1,3)$, with equality only for $C^*_n$. Here $C^*_n=C_n(n-4,1,0)$: a triangle with $n-4$ pendant vertices at one vertex and one at a second.
- Proposition 4.1 says every index in Table 1 satisfies (i)–(iv) ("detailed calculation processes are omitted"), and Theorem 4.3 restates Theorem 3.2 for all Table 1 indices.
- Table 1, row 4: fourth Sombor index, $f(x,y)=\frac{\pi}{2}\Big(\frac{x^2+y^2}{x+y}\Big)^2$, maximum over $\mathcal U_{n,3}$ listed as $C^*_n$.

## Counterexample

$H_n$: a 4-cycle $abcd$ with $n-4$ pendant vertices at $a$. It is unicyclic with diameter 3 (pendant to $c$). With $D=n-2$ and $q(x,y)=\frac{x^2+y^2}{x+y}$:

$$\frac{\mathrm{SO}_4(H_n)-\mathrm{SO}_4(C^*_n)}{\pi/2}=\frac{200D^5-1001D^4-7410D^3-25037D^2-52860D-36036}{100(D+2)^2(D+3)^2}.$$

After $D=E+11$ (that is, $n=E+13$) the numerator has only positive coefficients (200, 9999, 190546, 1665707, 6018172, 4044876), so the difference is positive for every $n\ge13$. It grows like $\pi D$.

Smallest case, $n=13$: $\mathrm{SO}_4(H_{13})\approx1764.25755>\mathrm{SO}_4(C^*_{13})\approx1762.33941$; exactly, the difference is $\frac{\pi}{2}\cdot\frac{1011219}{828100}$. Exhaustive search over all unicyclic graphs with 13 vertices finds $H_{13}$ as the maximum. For $n\le12$ the theorem holds.

## Why

Hypothesis (i) fails on integer degrees for this $f$: $q(1,y)>q(2,y)$ for $y\ge4$ (for example $q(1,4)=17/5>q(2,4)=10/3$). So Proposition 4.1 is wrong for row 4. It is wrong for row 3 (third Sombor, $\sqrt2\pi q$) too, but the diameter-3 statement still held there in every check.

## What still holds

Exhaustive checks found no other failure of the paper's statements:

- Trees (Theorem 2.2), all trees with $n\le21$: $T^*_{n,d}$ is the maximum for Sombor, reduced Sombor, third Sombor, fourth Sombor, Euler Sombor and general Sombor $\alpha\in\{0.5,\dots,0.99\}$ in all 136 pairs (`results/trees_exhaustive_n_le_21.txt`).
- Unicyclic, all connected unicyclic graphs with $n\le13$, diameters 2, 3 and $\ge4$: only the fourth Sombor row at $n=13$, $d=3$ fails (`results/unicyclic_exhaustive_n_le_13.txt`). A nonstandard reading of the third Sombor index, $\sqrt2\pi\sqrt{x^2+y^2}/(x+y)$, also fails at $n=13$, $d=5$, but the standard definition (and the paper's) is $\sqrt2\pi(x^2+y^2)/(x+y)$, so that is not counted.

## Checks

- `code/so4_proof.py`: the symbolic difference above (sympy, exact rationals). Output `results/fourth_sombor_symbolic.txt`.
- `code/so4_family.py`: second code path; builds $H_n$ and $C^*_n$ in networkx, checks unicyclic and diameter 3, checks the paper's closed formula for $C^*_n$ against the built graph, and compares in exact fractions for $5\le n\le2000$. Output `results/fourth_sombor_family_exact.txt`; graph files `results/so4_H13.g6`, `results/so4_Cstar13.g6`.
- `code/ucheck_U.py`: exhaustive over unicyclic graphs (nauty geng), floating point; `code/tdiam.c` + `code/tcheck.py`: exhaustive over trees (nauty gentreeg), 30-digit mpmath.

## Literature check

Searched Nov 26 for errata or later work on Sombor-type maxima of unicyclic graphs with given diameter. Earlier papers cover the Sombor index (arXiv 2107.10673), the general Sombor index (arXiv 2208.00418) and the Euler Sombor index, none for the fourth Sombor index. No erratum found. The table and theorem statements were read from the paper's own PDF text layer, not just a summary.
