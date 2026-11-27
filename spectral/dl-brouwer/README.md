# Distance-Laplacian analogue of Brouwer's conjecture (Zhou–Wang–Chai 2025): false as stated for all connected graphs; already known false

Checked Nov 27 2026, about 01:06–01:10 UTC. Not posted anywhere.

## Statement

As given in S. Huang, arXiv 2606.06945 (June 2026, read through a fetch tool): Zhou, Wang, Chai (Comput. Appl. Math. 44 (2025) #138) proposed that every connected $G$ on $n$ vertices satisfies $U_r(G) \le W(G) + \binom{r+2}{3}$ for $1 \le r \le n$, where $U_r$ is the sum of the $r$ largest eigenvalues of $D^L = \mathrm{Tr} - D$ and $W$ the Wiener index. Zhou et al.'s abstract only says they prove it for diameter 1 and for diameter 2 with large maximum degree; their exact wording of the conjecture was not seen. Huang proves it for diameter 2 except $K_{1,3}$ ($r = 2$) and $K_{1,4}$ ($r = 3$), so the statement was already known false; Huang also proves it for diameter $\le D$ when $n \ge \lceil \tfrac49 (D+1)^3 \rceil$, and asks to sharpen these thresholds.

## What we add (minor)

- **Paths fail for every $n \ge 4$** (`fam.py`): $P_4$ at $r = 2$: $U_2 = 13 + \sqrt5 \approx 15.236 > 14 = W + 4$. The excess grows fast: about 28.2 at $n = 10$ ($r = 7$), 249 at $n = 20$, 56,092 at $n = 120$ ($r = 87$, against $W = 287{,}980$). Cycles $C_6, C_{10}, C_{20}, C_{40}$ satisfy it.
- **Exhaustive, every connected graph on at most 10 vertices** (`dlbd.cpp`): violators by diameter at $n = 10$: diameter 2: 0 of 4,116,896; 3: 0 of 6,959,721; 4: 26 of 598,913; 5: 1,065; 6: 1,876 of 2,928; 7, 8, 9: all. Diameter-3 violators occur only for $n \le 8$ (2 graphs at $n = 8$), which bears on Huang's diameter-3 threshold ($n \ge 29$ proved).
