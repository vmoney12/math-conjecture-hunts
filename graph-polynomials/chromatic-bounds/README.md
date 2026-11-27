# Tomescu and Brown–Erey upper bounds on chromatic polynomials

**Statements** (as surveyed by Zhang, arXiv:2310.16382; Brown–Erey, arXiv:1611.09545):
- **Tomescu.** If $G$ is connected with $\chi(G)=k\ge4$ and $n$ vertices, then $P(G,x)\le (x)_k\,(x-1)^{n-k}$ for every integer $x\ge k$. This is proven only at $x=k$ (Fox–He–Manners) and for $k=4,5$ (Knox–Mohar).
- **Brown–Erey Conj. 3.2.** If $G$ is 2-connected with $\chi(G)=k\ge4$ and $n>k$, then $P(G,x)\le (x-1)(x-2)\cdots(x-k+1)\big((x-1)^{n-k+1}+(-1)^{n-k}\big)$ for $x\ge k$. The bound is attained by $K_k$ glued along an edge to $C_{n-k+2}$; `networkx` confirms this for four such graphs.

**Result: both hold for every graph on at most 10 vertices.** That covers all 11,716,571 connected graphs and all 9,743,542 2-connected graphs on 10 vertices.

| $n$ | Tomescu: connected graphs with $\chi\ge4$ tested | Brown–Erey: 2-connected graphs with $\chi\ge4$, $n>\chi$, tested | violations |
|---|---|---|---|
| 8 | 5,899 | 4,318 | 0 |
| 9 | 179,403 | 143,105 | 0 |
| 10 | 9,702,211 | 8,322,402 | 0 |

At $n=10$:
- Tomescu split by $\chi$ from 4 to 10: 7,694,428 / 1,890,221 / 113,272 / 4,125 / 156 / 8 / 1.
- Brown–Erey split by $\chi$ from 4 to 9: 6,530,233 / 1,686,975 / 101,409 / 3,643 / 135 / 7.

**Method.**
1. $P(G,x)=\sum_j a_j\,(x)_j$, where $a_j$ counts partitions into $j$ independent sets, enumerated exactly (`tb.c`, `tb2.c`).
2. $\chi$ is the least $j$ with $a_j>0$.
3. $D=B-P$, where $B$ is the bound, is checked exactly with 128-bit integers at every integer $x\in[k,3n]$, and at every real $x\in[k,2n]$ on a $1/16$ grid in floating point. The full $1/64$ grid on $[k,3n]$ was used for $n\le9$.
4. As a positive control, the same code with $k=3$ allowed flags the 5-cycle, as expected, since Tomescu's bound fails for $k=3$.

Graphs come from nauty `geng -c` (connected) and `geng -C` (2-connected).
