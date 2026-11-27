# Abiad–Taranchuk–van Veluw Problem 11 (folded 7-cube): held for every feasible parameter set with valency up to 3000

Worked out Nov 27 2026, about 02:20–02:28 UTC. Not posted anywhere. No counterexample; a "held" item.

## The question

A. Abiad, V. Taranchuk, T. van Veluw, "On the sum of the largest and smallest eigenvalues of odd-cycle free graphs", Electron. J. Combin. 33(2) (2026) #P2.31, Problem 11 (read through a fetch tool): does the folded 7-cube attain the largest $(\lambda_1+\lambda_n)/n$ among $\{C_3, C_5\}$-free distance-regular graphs of diameter 3? (It gives $(7-5)/64 = 1/32$.)

## Reduction

A bipartite graph has $\lambda_1 + \lambda_n = 0$. A non-bipartite distance-regular graph of diameter 3 with no 3- or 5-cycles has odd girth 7 $= 2D+1$, so $a_1 = a_2 = 0 < a_3$: its intersection array is $\{k, k-1, k-c_2;\ 1, c_2, c_3\}$ with $c_2 \le c_3 \le k-1$. Such a graph has eigenvalues those of the $4\times 4$ tridiagonal matrix, and its parameters must pass the standard necessary conditions: $k_2 = k(k-1)/c_2$ and $k_3 = k_2(k-c_2)/c_3$ integers, $nk$ and $k_3 a_3$ even, and every eigenvalue multiplicity (Biggs' formula) a positive integer.

If $c_2 \le (k-1)/32$ then $n > k_2 \ge 32k$, so $(\lambda_1+\lambda_n)/n < k/n < 1/32$; only $c_2 > (k-1)/32$ needs checking.

## Result (`sweep.py`, `sweep2.py`, `sweep3000.txt`)

Every array with $3 \le k \le 3000$ was tested. Only 9 pass the conditions above; the largest ratio is the folded 7-cube's:

| array | $n$ | $(\lambda_1+\lambda_n)/n$ |
|---|---|---|
| $\{7,6,5;1,2,3\}$ (folded 7-cube) | 64 | 1/32 = 0.03125 |
| $\{4,3,3;1,1,2\}$ (Odd graph $O_4$) | 35 | 1/35 = 0.02857 |
| $\{13,12,10;1,3,4\}$ | 196 | 0.02551 |
| $\{7,6,6;1,1,2\}$ | 176 | 0.01705 |
| $\{22,21,20;1,2,6\}$ (truncated Golay coset graph) | 1024 | 0.01172 |
| $\{23,22,21;1,2,3\}$ | 2048 | 0.00684 |
| $\{105,104,100;1,5,30\}$ | 9570 | 0.00679 |
| $\{16,15,15;1,1,2\}$ | 2057 | 0.00486 |
| $\{56,55,55;1,1,2\}$ | 87837 | 0.00051 |

So any counterexample needs valency above 3000. Which of the other arrays are realised was not looked up. This is not a proof: no bound for large $k$ was found.

## Literature

Only the paper itself was read (its House of Graphs search found nothing better). Distance-regular graph tables were not consulted.
