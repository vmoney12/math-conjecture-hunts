# Chollet's permanent conjecture on graph Laplacians: held (quick check)

Nov 27 2026, 03:08–03:10 UTC. Not posted anywhere.

Chollet (1982), as stated in the abstract of Pant–Singh, arXiv 2604.24192 (abstract only read): $\operatorname{per}(A \circ B) \le \operatorname{per}(A)\operatorname{per}(B)$ for Hermitian PSD $A, B$. The general conjecture is well known and open; this only tries the Laplacian case the paper works with.

`chol.c n mode` (Ryser's formula, exact 128-bit integers) takes every graph $G$ on $n$ vertices up to isomorphism and every labeled $H$ on the same vertex set, with $A, B$ = Laplacian $L$ (mode 0), signless Laplacian $Q$ (mode 1) or $L(G), Q(H)$ (mode 2). For $n = 3$ to 6 (5,111,808 pairs per mode at $n = 6$): no violation. The largest ratio $\operatorname{per}(A\circ B)/(\operatorname{per}A \operatorname{per}B)$ apart from equality is 0.503 ($L \circ L$, both $K_6$), 0.300 ($Q \circ Q$), 0.364 ($L \circ Q$), so Laplacians sit far inside the inequality and a counterexample there would need much larger graphs, if any.
