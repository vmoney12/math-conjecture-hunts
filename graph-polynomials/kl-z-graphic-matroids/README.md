# Kazhdan–Lusztig and Z-polynomials of graphic matroids: real-rootedness

**Questions.**
1. Gedeon–Proudfoot–Young (survey, arXiv:1611.07474, Conjecture 3.2) conjectured that the Kazhdan–Lusztig polynomial $P_M(t)$ of every matroid has only real, negative zeros.
   - In general this is now false. Cheng and Liu (arXiv:2607.24186, 2026) give a simple binary matroid of rank 7 on 114 points whose $P_M$ has two nonreal zeros. They also give non-unimodal examples. All their examples come from deleting points of finite projective geometries.
   - Nobody seems to have asked whether **graphic** matroids can fail. I tested that.
2. Proudfoot–Xu–Young conjectured that the $Z$-polynomial $Z_M(t)=\sum_F t^{\operatorname{rk}F}P_{M/F}(t)$ of every matroid is real-rooted. This is still open; the papers above do not disprove it.

**Result.** Both polynomials are real-rooted for the graphic matroid of every graph on at most 9 vertices.
- That covers all 12,113 connected graphs on at most 8 vertices and all 194,066 2-connected graphs on 9.
- $P$ and $Z$ are multiplicative over blocks, so the 2-connected graphs settle the rest.
- No coefficient of $P$ is negative and every $P$ is log-concave.

**Method** (`kl.c`).
- The flats of $M(G)$ are the partitions of $V$ into blocks that induce connected subgraphs.
- For a flat $F=\pi$, the restriction is the direct sum of the $M(G[B])$ and the contraction is $M(G/\pi)$.
- $P$ comes from the Elias–Proudfoot–Wakefield recursion $t^{d}P(t^{-1})-P(t)=\sum_{F\neq\emptyset}\chi_{M|F}(t)P_{M/F}(t)$.
- Values for every connected graph on at most 8 vertices sit in full labeled lookup tables. The table counts match OEIS A001187 exactly; for 8 vertices that is 251,548,592 labeled connected graphs.
- `rr.py` tests real-rootedness exactly, with Sturm sequences over $\mathbb Q$ on the square-free part.

**Checks.**
- Every graph passed the recursion's own consistency check: the top half of the right side reproduces $t^dP(t^{-1})$, and $Z$ comes out palindromic.
- The braid matroids give $P_{K_6}=1+16t+15t^2$, $P_{K_7}=1+42t+175t^2$ and $P_{K_8}=1+99t+1225t^2+735t^3$. See `braid_K4_K8.txt`.
- `klref.py` is a separate implementation that builds flats from edge-set closures and uses Möbius functions. It agrees exactly on all 143 connected graphs up to 6 vertices, 150 random 7-vertex graphs, 30 random 8-vertex graphs and 2 graphs on 9.

**Data.** `kl_z_2conn9.txt.gz` has one line per graph: its graph6 string, then the coefficients of $P$ and of $Z$.

**Not done.** 10 vertices: 9,743,542 2-connected graphs, averaging about 20,000 flats each, and 9-vertex quotients would need a canonical-labeling step.
