# Mohar's median-eigenvalue conjecture: held on small graphs

Worked out Nov 26–27 2026, about 23:50–00:30 UTC. Not posted anywhere. No counterexample; this is a "held" item.

## The conjecture

As stated in arXiv 2608.09353 (Conjecture 1.2, read through a fetch tool): for a graph $G$ on $n$ vertices with maximum degree $d \ge 2$, let $\lambda_1 \ge \dots \ge \lambda_n$ be its adjacency eigenvalues, $h = \lfloor (n+1)/2 \rfloor$, $\ell = \lceil (n+1)/2 \rceil$, and $R(G) = \max(|\lambda_h|, |\lambda_\ell|)$. Then $R(G) \le \sqrt{d-1}$. Sharp at incidence graphs of projective planes.

Status as reported there (the cited papers were not read directly): $d = 3$ proved by Mohar ($R \le \sqrt2$); the triangle-free case, and the upper half $\lambda_h \le \sqrt{d-1}$ for every graph, proved by Acharya–Jiang–Zhang (arXiv 2603.27434). So what is open is the lower median $\lambda_\ell \ge -\sqrt{d-1}$ for graphs with triangles.

## Checks (`med.cpp`, `mann.cpp`)

Margins are $\max(R - \sqrt{d-1})$; a positive value would be a counterexample.

- **Every graph on 10 vertices** (`med10.txt`, all 12,005,162 with maximum degree at least 2, connected or not): no violation. Closest per maximum degree: $d = 2$: 0 (cycles, equality); $d = 3$: $-0.414$; $d = 4$: $-0.318$; $d = 5$: $-0.496$; $d = 6$: $-0.236$; $d = 7$: $-0.831$; $d = 8$: $-1.028$; $d = 9$: $-1.210$. All graphs on at most 9 vertices were checked earlier the same way, with no violation.
- **Every graph on 11 vertices with maximum degree 2 to 4** (`med11_D4.txt`, 868,305 graphs, connected or not): no violation; closest $-0.732$ at $d = 4$.
- **Every connected 4-regular graph on 12 to 15 vertices** (`reg4.txt`: 1,544; 10,778; 88,168; 805,491 graphs): no violation; closest $-0.318$ (even $n$) and $-0.732$ (odd $n$). The 16-vertex run was interrupted.
- **Annealing** over graphs with maximum degree at most $D$, $D = 4$ to 7, $n = 11$ to 28 (`mann_out.txt`; 4 restarts of 300,000 edge-toggle steps each, scored against $\sqrt{D-1}$, which only makes violations easier to hit): best margin $-0.318$ ($D = 4$), $-0.382$ ($D = 5$), $-0.359$ ($D = 6$), $-0.449$ ($D = 7$), all negative.


## Literature check

Only 2608.09353's account of the status was read. The conjecture is well known and has been tried by others, so a small-graph search was always unlikely to find a counterexample.
