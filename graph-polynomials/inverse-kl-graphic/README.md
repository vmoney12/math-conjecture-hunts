# Inverse KL and inverse Z polynomials of graphic matroids

Checked Nov 27 2026. No counterexample to an open conjecture.

## Definitions used
- $Q_M$ (inverse Kazhdan–Lusztig): $P\cdot\hat Q=\delta$ in the incidence algebra, $\hat Q_M=(-1)^{\mathrm{rk} M}Q_M$. For a connected graph $G$ on $n$ vertices, flats are partitions $\pi$ of $V$ into connected blocks, so
  $Q_G=-\sum_{\pi\ne\text{discrete}}(-1)^{n-|\pi|}\prod_{B\in\pi}P(G[B])\,Q(G/\pi)$.
- $Y_M$ (inverse Z, Gao–Ruan–Xie arXiv 2507.01332 eq. 2–3): $Y_M=\sum_F(-1)^{\mathrm{rk}(M/F)}\mu(M/F)\,t^{\mathrm{rk}(M/F)}Q_{M|F}(t)$.
- $B(Q)=\sum_i\binom{s}{i}q_it^i$, $s=\deg Q$ (Xie–Zhang). This normalization reproduces the published roots $-1.0297\pm0.1097i$ of the Braden–Ferroni–Matherne–Nepal counterexample.

## Checks of the code
- Every $Y_G$ came out palindromic of degree $\mathrm{rk}$, with nonnegative coefficients, and $\deg Q_G<\mathrm{rk}/2$. These are independent of how $Q$ was computed, so they validate it.
- $Q_{K_3}=2$, $Q_{C_4}=Q_{U_{3,4}}=3+2t$ (closed form), fans $F_3,F_4$: $4+t$, $8+4t$ (Gao–Li–Li values).
- Braid matroids by partition type (braid.py) agree with the graph code for $K_3,\dots,K_9$.

## Results
| Conjecture | Range checked | Outcome |
|---|---|---|
| Gao–Xie: $Q_M$ log-concave, no internal zeros | all connected graphs ≤ 8 vertices (12,113), all 2-connected 9-vertex graphs (194,066; $Q,Y$ multiplicative over blocks), braid $K_n$ for $n\le50$ | held |
| Gao–Ruan–Xie Conj 1.4: $Y_M$ unimodal | same | held |
| Gao–Ruan–Xie Conj 1.5: $Y_M$ log-concave, no internal zeros | same | held |
| Xie–Zhang: $B(Q_M)$ real-rooted (already disproved, BFMN 2510.01086, 21-element corank-2 matroid) | graphs ≤ 9 vertices: held. Braid $K_n$: fails at $n=22$ and every $n\ge24$ to 34 ($n=23$ holds) | already disproved; braid matroid $M(K_{22})$ is a graphic counterexample, $B(Q)$ has roots $-1.7564\pm0.1863i$ (mpmath, 60 digits) |
| Extras | $P_G$ and $Z_G$ real-rooted for braid $K_n$, $n\le34$; $Q$ not real-rooted from 6 vertices (no conjecture claims it) | — |

Files: ikl.c (graphs, needs ../../../../.. kl cache, see code), braid.py, braidtest.py, test.py, cls_qy.txt (all connected graphs ≤ 8: P, Q, Y), braid50.txt, results_2connected_n9.txt.
