# Caporossi–Chasset–Furtula distance energy conjectures (GERAD G-2009-64): exhaustive checks to 10 vertices, two short proofs

Checked Nov 26 2026, about 19:05–19:40 UTC. Not posted anywhere.

## Source

G. Caporossi, E. Chasset, B. Furtula, "Some conjectures and properties on distance energy", Les Cahiers du GERAD G-2009-64, read through a fetch tool (text conversion; some formulas came out garbled). $D$ is the distance matrix of a connected graph and $ED(G) = \sum |\lambda_i(D)|$. The paper's AutoGraphiX search covered $12 \le n \le 30$.

## Results

| Conjecture (as read) | Result |
|---|---|
| 1. A complete multipartite graph with every part of size $\ge 2$ has $ED = 4(n-p)$ ($p$ parts) | **True, short proof below.** Likely known. |
| 2. $P_n$ has maximum $ED$ among connected graphs | Holds for every connected graph to 10 vertices (11,716,571 at $n = 10$); $P_n$ is the unique maximiser. Not proved here. Later papers (arXiv 1412.8215; Mathematics 9(4) 360) prove it only for special classes. |
| 3. $ED \ge 4(n - 1 - m/n)$ | **True, short proof below.** Tight at $K_n$. |
| 4. For $m \le (n-2)(n-3)/2$ the maximisers are kites | Holds for every graph to 10 vertices (kite test in `conj4.py`). |
| 5. Dense-range upper bound (formula inferred from a garbled extraction): $ED \le 4n(n^2-2m-n)/(n^2-2m)$ for $(n-2)(n-3) \le 2m \le n(n-3)$ | Under this reading it **fails for $n = 5,\dots,10$**, only at $m = (n-2)(n-3)/2$, on the kite $K_{n-3}$ + a vertex joined to $n-5$ clique vertices + a pendant path of length 2. Slack $-2.46, -3.34, -2.58, -1.80, -0.98, -0.131$ for $n = 5..10$. It holds for every graph in the range at $n = 11$ (min slack $\approx 0.195$) and $n = 12$ (403,898,973 connected graphs, `dec_12.txt`; slack 0 at $K_{3,3,3,3}$, $m = 54$, and $K_{4,4,4}$, $m = 48$, where $ED = 4(n-p)$ equals the bound exactly, so the bound is tight there), and on every kite to $n = 60$. Since the paper only claims $12 \le n \le 30$ and the formula itself is uncertain, this is a minor note, not a counterexample. |
| 6. $ED \le 2(n-1) + (n(n-1)/2 - m)(5n+6)/(3n)$ for $2m \ge n(n-3)$ | Holds for every graph to 12 vertices; tight at $K_n$. |

## Proof of Conjecture 3

For a connected graph, $D$ has trace 0, so the positive eigenvalues sum to $ED/2$, and $ED \ge 2\lambda_1(D)$. By Rayleigh with the all-ones vector, $\lambda_1(D) \ge \mathbf 1^T D \mathbf 1 / n = 2W/n$, where $W$ is the Wiener index. Each of the $m$ adjacent pairs has distance 1 and each of the other $\binom n2 - m$ pairs has distance $\ge 2$, so $W \ge n(n-1) - m$. Hence $ED \ge 4W/n \ge 4(n-1-m/n)$. ∎

## Proof of Conjecture 1

Let the parts have sizes $n_1,\dots,n_p \ge 2$. Then $D_{uv} = 1$ across parts and $2$ inside a part. Vectors that sum to zero on one part and vanish elsewhere are eigenvectors with eigenvalue $-2$, giving multiplicity $n - p$. The remaining $p$ eigenvalues are those of the quotient $B = \mathbf 1 \mathbf n^T + \operatorname{diag}(n_i - 2)$, which is similar to $\operatorname{diag}(n_i-2) + \sqrt{\mathbf n}\sqrt{\mathbf n}^T$, a PSD matrix plus a rank-one PSD matrix. So those $p$ eigenvalues are $\ge 0$, and $ED = 2 \cdot 2(n-p) = 4(n-p)$. ∎

## Files

- `de.cpp`: reads connected graph6, computes $ED$; records max $ED$ per edge count with tied graphs, and the slack of Conjectures 3, 5, 6. Outputs `de_4.txt`–`de_10.txt` (`de_10_0/1.txt` are the two shards).
- `dec.cpp`: reads graphs on few edges and complements them, for the dense range (Conjectures 5 and 6) at $n = 11$ and $12$ (`dec_11.txt`, `dec_12.txt`, the latter 64 minutes over complements with up to 21 edges).
- `conj4.py`: kite checker (tested: star and $C_5$ not kites; $P_5$, lollipop, $K_4$ and a kite are).
- `kites.py`, `kites_out.txt`: Conjecture 5 on all kites to $n = 60$.
- Both proofs were also checked numerically (2,000 random connected graphs, no violation of $ED \ge 2\lambda_1 \ge 4(n-1-m/n)$; complete multipartite graphs with parts (2,2), (2,3,4), (5,2,2,7), (3,3,3,3,3), (2,9) give exactly $4(n-p)$).
