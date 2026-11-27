# Shor's peak conjecture for the distance characteristic polynomial of trees: holds for every tree to 25 vertices

Checked Nov 26 2026, 18:40–19:43 UTC. Not posted anywhere.

## Statement

Source: Hogben–Reinhart survey (arXiv 2103.00647, Conjecture 2.10), also Wagner (arXiv 2104.14516, Conjecture 2.7, listed there as open); originally Shor, reported by Collins (1985). For a tree $T$ on $n$ vertices let $\det(D - xI) = \sum_k \delta_k x^k$ and $d_k = |\delta_k| / 2^{n-k-2}$ for $0 \le k \le n-2$. The conjecture: the sequence $d_k$ peaks at some $k$ with $\lfloor n/2 \rfloor \le k \le \lceil (1 - 1/\sqrt5)\, n \rceil$.

## Results

Every tree on $n \le 25$ vertices (104,636,890 trees at $n = 25$) has its peak inside the range, and in fact at $\lfloor n/2 \rfloor$ or $\lfloor n/2 \rfloor + 1$:

| n | trees | range | peaks |
|---|---|---|---|
| 19 | 317,955 | [9, 11] | 9: 31,979; 10: 285,976 |
| 20 | 823,065 | [10, 12] | 10: 820,068; 11: 2,997 |
| 21 | 2,144,505 | [10, 12] | 10: 97,028; 11: 2,047,477 |
| 22 | 5,623,756 | [11, 13] | 11: 5,500,441; 12: 123,315 |
| 23 | 14,828,074 | [11, 13] | 11: 280,568; 12: 14,547,506 |
| 24 | 39,299,897 | [12, 14] | 12: 36,318,155; 13: 2,981,742 |
| 25 | 104,636,890 | [12, 14] | 12: 777,602; 13: 103,859,288 |

(n ≤ 18 was done earlier the same way, all inside.) For paths, the peak is at the upper end $\lceil(1-1/\sqrt5)n\rceil$ for 114 of the $n \le 600$ (n = 9, 18, 27, 36, 45, 47, 54, …) and one below it otherwise (`gap_out.txt`), so the upper bound is tight and never exceeded by paths. The path's peak minus $(1-1/\sqrt5)n$ stays between $-0.81$ and $0.20$ for $100 \le n \le 600$, and at $n = 1000, 1500, 2000$ (`off.py`, `off_out.txt`).

## Method

- `shor.cpp`: for each tree from `nauty-gentreeg`, distances by BFS, long double eigenvalues (Eigen), expand $\prod(x - \lambda_i)$, compute $d_k$, record the peak. The closest call between the top two $d_k$ was a relative margin of $6 \times 10^{-9}$ (n = 25), between two positions both inside the range, so rounding cannot move a peak out. `shor2.cpp` also records how close $d_{\lfloor n/2\rfloor - 1}$ and $d_{\lceil\cdot\rceil + 1}$ come to the peak.
- `run.sh`: four shards per $n$; outputs `out_n_r.txt`, timings in `progress.txt`.
- `pathpeak.py`: exact integer distance characteristic polynomial of $P_n$ through $D^{-1} = -L/2 + uu^T/(2(n-1))$ with $u = 2 - \deg$; checked against numpy for $n \le 11$. `gap.py` and `off.py` (outputs `gap_out.txt`, `off_out.txt`) track the path's peak against the upper end of the range to $n = 600$, and at $n = 1000, 1500, 2000$.
