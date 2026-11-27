# Mitra–Bhoumik, arXiv 2509.14389, Conjecture 5.5

Conjecture: for $n\ge6$ the sunlet $C_n\odot K_1$ (a cycle with one pendant vertex at each cycle vertex; $2n$ vertices, $2n$ edges) is determined by its Laplacian permanental polynomial $\psi(L;x)=\operatorname{per}(xI-L)$ and by its signless one $\psi(Q;x)=\operatorname{per}(xI-Q)$. The paper proves $n=3,4,5$.

## Result: holds for $n=6,7,8$, against all graphs (connected or not)
- Both polynomials fix the order and edge count, and their second coefficient fixes $\sum d_i^2$ (Liu–Wu). So every graph with $2n$ vertices and $2n$ edges (nauty-geng, disconnected ones included) with the same $\sum d_i^2$ was compared.
- `lperm.c`/`lperm2.c`: exact `__int128` Ryser permanents of $xI-L$ and $xI-Q$ at $x=0,\dots,2n$ ($2n+1$ values fix a monic degree-$2n$ polynomial); `lperm2` first screens by the value at $x=0$. `pcheck.py` checks the permanent code against brute force.
- $n=3,4,5$ (sanity, the paper's theorems): only the sunlet itself matches.
- $n=6$: 39,243 graphs, 3,177 with the same $\sum d^2$, only the sunlet matches either polynomial.
- $n=7$: 628,635 graphs, 32,095 candidates, only the sunlet.
- $n=8$: 11,353,457 graphs, 340,389 candidates, only the sunlet.

No counterexample. Not relayed.

## Remark 3.8 (regular spiders $S_{n,m}$, $n$ legs of length $m$, open for $m\ge3$)
Same method against every graph with $1+nm$ vertices and $nm$ edges: $S_{3,3}$ (10 vertices, 1,103 graphs), $S_{4,3}$ and $S_{3,4}$ (13 vertices, 46,415 graphs), $S_{5,3}$ and $S_{3,5}$ (16 vertices, 2,821,116 graphs). Each is the only graph with its Laplacian, and with its signless Laplacian, permanental polynomial. Targets in `spiders.txt`.
