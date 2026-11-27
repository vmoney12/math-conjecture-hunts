# Van Dam–Koolen–Xia question: bipartite graphs with four eigenvalues and more than four valencies — block constructions only

Worked out Nov 27 2026, about 01:42–01:50 UTC. Not posted anywhere. No example found; this is an "explored" note, not a result.

Question (van Dam–Koolen–Xia, ELA 28 (2015) Problem 2.2; repeated as Problem 3.7 in Belardo–Cioabă–Koolen–Wang, arXiv 1907.04349): are there connected bipartite graphs with four distinct eigenvalues and more than four distinct valencies? As of 2015 the best known example has four valencies (28 vertices from the Fano plane, spectrum $\pm\sqrt{72}, \pm\sqrt2^{(13)}$, valencies 3, 4, 10, 11); a later status was not found.

Facts used: four eigenvalues forces a square nonsingular biadjacency matrix $N$ with $NN^T = b^2 I + s\,kk^T$ (a uniform multiplicative design), so common-neighbour counts are $s k_i k_j$ and degrees $b^2 + s k_i^2$.

Searches (all exhaustive within their family, none found five or more valencies):
- `srch.cpp`: $r \times r$ block matrices over one symmetric design $P$ (blocks $0, J, P, J-P$), sign pattern a weighing matrix; $r \le 4$, designs: trivial $(v,1,0)$ for $v \le 40$, projective planes of order $\le 11$, Hadamard designs to $v = 39$, (16,6,2), (25,9,3), (36,15,6), (37,9,2), (40,13,4), (45,12,3), (56,11,2), (64,28,12). Only $r = 2$ works, and only from the Fano plane (Ryser's example).
- `srch2.cpp`: different designs with equal $n = \kappa - \lambda$ on different classes (so classes of different sizes). New-looking $r = 2$ examples with four valencies appear, e.g. (13,4,1) with (11,5,2): left valencies 4, 19, right 15, 6 (48 vertices); (21,5,1) with (15,7,3): 5, 29 / 20, 8 (72 vertices); (31,6,1) with (19,9,4): 6, 41 / 25, 10 (100 vertices). Not checked against the literature (they may be in Ryser's or van Dam–Spence's families). Nothing for $r \ge 3$.
- `srch3.cpp`: several components (each a design with a weighing pattern of order $\le 4$, common $b^2 \in \{1,2,3,4\}$), 0/J blocks elsewhere, up to 4 classes per side: nothing beyond $r = 2$.

The van Dam–Spence UMD paper (JCTA 107 (2004) 127–142) was not read.
