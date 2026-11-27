# Albright et al. Kemeny's constant edge-derivative conjectures (arXiv 2211.01495): Conjectures 3.4 and 3.5 are false

Worked out Nov 26 2026, about 19:45–20:00 UTC. Not posted anywhere. Literature check (below) found no earlier refutation, but it was not exhaustive.

## The conjectures

C. Albright, K. P. Hadaway, A. Holcombe Pomerance, J. Jeffries, K. J. Lorenzen, A. K. Nix, "On the edge derivative of the normalized Laplacian with applications to Kemeny's constant", arXiv 2211.01495 (2022 Iowa State REU; version dated July 17, 2023). Read through a fetch tool (text conversion).

- $\mathcal L = I - D^{-1/2} A D^{-1/2}$, Kemeny's constant $K(G) = \sum_{\lambda \ne 0} 1/\lambda$ over the eigenvalues of $\mathcal L$.
- The edge derivative $dK/d\{x,y\}$ is the derivative at $t = 0$ when the weight of the pair $\{x,y\}$ goes from $a_{xy}$ to $a_{xy} + t$ (an edge gets heavier; a non-edge becomes a new edge of weight $t$). Degrees change with the weight.

**Conjecture 3.4.** For a given $n$, the edge derivative of Kemeny's constant on simple graphs of order $n$ is largest on the lollipop $L_{3,n-3}$ ($K_3$ joined by a bridge to a path on $n-3$ vertices) at the far edge. The value is $O(n)$.

**Conjecture 3.5.** For a given $n$, it is smallest on the path $P_n$ at the non-edge joining its ends. The value is $O(n^3)$.

The paper says both were checked for $n \le 7$. Its Table 2 lists the path values for $n = 5,\dots,12$; ours agree to every printed digit ($-9.375, -19.2, -34.03, -54.86, -82.69, -118.52, -163.35, -218.18$), and the one readable entry of Table 1 ($1.06$ for $L_{3,2}$) also agrees, so the definition used here is theirs.

## Results

**Conjecture 3.4 is false for every $n$ from 8 to at least 200.** At $n = 8$, the lollipop $L_{4,4}$ ($K_4$ plus a path on 4 vertices) has far-edge derivative $701/200 = 3.505$, while $L_{3,5}$ has $421/128 = 3.2890625$. Exhaustive search over all 11,117 connected graphs on 8 vertices puts the maximum at $L_{4,4}$ (far edge), and over all 261,080 on 9 vertices at $L_{4,5}$ (far edge, $4.384298$ against $3.981481$ for $L_{3,6}$), and over all 11,716,571 on 10 vertices at $L_{5,5}$ (far edge, $1187/225 \approx 5.275556$, `k_10_0.txt`, `k_10_1.txt`). Among lollipops the best clique size grows with $n$: $r = 5$ at $n = 10$–$12$, $r = 9$ at $n = 22$–$25$, $r = 27$ at $n = 100$, $r = 36$ at $n = 150$ (`lolli_out.txt`). (At $n = 4$ the path $P_4$, with $4/9$, also beats the paw $L_{3,1}$, with $5/32$; the paper may have meant $n \ge 5$.)

The $O(n)$ part looks right: the best lollipop value divided by $n$ rises slowly (0.53 at $n = 10$, 1.20 at $n = 100$, 1.29 at $n = 150$), and a leading-order estimate below gives $2(n-r)\big[(a+1)^2 + \tfrac13\big]/(a+2)^2$ with $a \approx r^2/(n-r)$, which stays below $2n$.

**Conjecture 3.5 is false from $n = 11$ on, and the minimum is of order $n^4$, not $n^3$.** Take the barbell $B(3,3,5)$: two triangles joined by a path with 5 internal vertices ($n = 11$, attached at one vertex of each triangle). At the non-edge between a non-attachment vertex of each triangle, $dK = -24181/144 \approx -167.9236$, while the path's end non-edge gives $-3267/20 = -163.35$. With two cliques of size about $n/4$ and a path of about $n/2$ between them, the derivative is about $-n^4/128$ ($-0.00794\,n^4$ at $n = 180$, against $-0.164\,n^3$ for the path), so the barbell beats the path for every $n$ from 11 to 39 (all checked) and by a growing factor after that (2.2 at $n = 39$, 8.7 at $n = 180$). Exhaustive search keeps the path as the minimiser for $n \le 10$ (`k_*.txt`; at $n = 10$, $-3200/27 \approx -118.5185$).

**Conjecture 2.20** (the largest edge derivative of a simple normalized Laplacian eigenvalue is 1): holds for every connected graph to 10 vertices; the value 1 is reached, never exceeded.

## Exact checks (`exact.py`, `exact_out.txt`)

Kemeny's constant equals $\sum_{i<j} d_i d_j R_{ij} / (2m)$ (weighted degrees, effective resistances), and $\frac{d}{dt}L^+ = -L^+ b b^T L^+$ with $b = e_x - e_y$, so the derivative is an exact rational. Each value was also checked against a central or forward finite difference of the spectral definition $\sum 1/\lambda(\mathcal L)$ in 60-digit arithmetic (mpmath), agreeing to all printed digits:

| graph, pair | $K$ | $dK$ |
|---|---|---|
| $L_{3,5}$, far edge | 809/48 | 421/128 = 3.2890625 |
| $L_{4,4}$, far edge | 299/20 | 701/200 = 3.505 |
| $P_{11}$, end non-edge | 67/2 | −3267/20 = −163.35 |
| $B(3,3,5)$, triangle-to-triangle non-edge | 151/4 | −24181/144 ≈ −167.9236 |

## Leading-order estimates (heuristic, not used for the counterexamples)

For a pendant edge $\{u,v\}$ ($v$ the leaf), the resistance formula gives exactly $dK = \big(T_u - \tfrac12 - \tfrac12\sum_i \pi_i T_i\big)/m$, with $T_u = \sum_j d_j R_{uj}$ and $\pi_i = d_i/2m$. For a lollipop with clique degree mass $A \approx r^2$ and a path of $s$ vertices this is about $2[A^2 s + 2As^2 + \tfrac43 s^3]/(A + 2s)^2$, which is $\tfrac23 s$ for a fixed clique and tends to $2s$ as $A/s \to \infty$.

For a non-edge $\{x,y\}$ joining the two cliques of a barbell, the dominant term is $-\sum d_i d_j (u_i - u_j)^2/(2m)$ over cross pairs, where $u = L^+ b$; it is about $-r^2 s^2/2$, largest at $r = n/4$, $s = n/2$, giving $-n^4/128$.

## Files

- `kem.cpp`: for each connected graph (graph6), the normalized Laplacian spectrum, $M = \sum_{\lambda>0} v v^T/\lambda^2$, $dK = -\operatorname{tr}(M\, d\mathcal L)$ for every pair, and the eigenvalue derivatives (2.2) for simple eigenvalues. Outputs `k_4.txt`–`k_9.txt` (maximiser, minimiser, ties).
- `fd.py`, `fd_cases.txt`: the trace formula against finite differences on 25 random graphs (relative error $\le 3\times10^{-6}$, the finite-difference error).
- `ident.py`, `ident_out.txt`: identifies the extremal graphs and recomputes them in numpy.
- `lolli.py`, `lolli_out.txt`: all lollipops $L_{r,n-r}$ to $n = 200$.
- `minfam.py`, `minfam_out.txt`: every barbell $B(r_1, r_2, s)$ to $n = 39$ against the path.
- `asym.py`, `asym_out.txt`: growth of the best barbell to $n = 180$.

## Literature check

Read: the paper itself; Bini–Meini–Poloni arXiv 2508.21506 (derivative of Kemeny's constant as a centrality; cites the paper, does not discuss these conjectures); Kirkland–Li–McAlister–Zhang arXiv 2306.04005 (edge addition to trees, no mention). Searches found no later paper on these conjectures.
