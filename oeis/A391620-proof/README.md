# A391620 (Gus Wiseman, Dec 30 2025): the conjecture is true

Status: Nov 27, 2026, 00:19 UTC. Page read today (Nov 27, about 00:14 UTC). Nothing posted, nothing sent to the OEIS.

## The claim

$a(n)$ counts the partitions $y = (y_1 \ge y_2 \ge \dots \ge y_k)$ of $n$ that are not the first sums $(c_1 + c_2, c_2 + c_3, \dots)$ of any composition $c$ with all parts $> 1$.

Conjecture on the page: these are exactly the partitions of $n$ whose least part is $< 4$. The page's program computes $n \le 15$; no range is given.

## Proof

$y$ is the first sums of $c = (c_1, \dots, c_{k+1})$ exactly when $c_j + c_{j+1} = y_j$ for $j = 1, \dots, k$.

**Least part below 4 is never a first-sums partition.** If all $c_j \ge 2$, then $y_k = c_k + c_{k+1} \ge 4$.

**Least part at least 4 always is.** Put $c_1 = b$ and $c_{j+1} = y_j - c_j$. With

$$D_m = \sum_{i=1}^{m} (y_{2i-1} - y_{2i}) \ge 0 \quad (\text{nondecreasing in } m),$$

this gives $c_{2m+1} = b - D_m$ and $c_{2m+2} = y_{2m+1} + D_m - b$.

Let $M = \lfloor k/2 \rfloor$ (the last odd index is $2M + 1$) and take $b = 2 + D_M$. Then every odd-indexed part is $b - D_m \ge 2$. For an even-indexed part ($m \le \lfloor (k-1)/2 \rfloor$, so $m \le M$),

$$c_{2m+2} - 2 = y_{2m+1} - 4 - (D_M - D_m).$$

If $M = m$ this is $y_{2m+1} - 4 \ge 0$. If $M > m$,

$$D_M - D_m = \sum_{i=m+1}^{M} (y_{2i-1} - y_{2i}) \le y_{2m+1} - y_{2M} \le y_{2m+1} - 4,$$

because the gaps $y_{2i} - y_{2i+1} \ge 0$ left out of the sum only add to the telescoped total. So $c_{2m+2} \ge 2$ as well, and $c$ is a composition with all parts $\ge 2$ whose first sums are $y$. $\blacksquare$

Hence

$$a(n) = p(n) - p_{\ge 4}(n), \qquad \sum_{n \ge 1} a(n) x^n = \prod_{k \ge 1} \frac{1}{1 - x^k} - \prod_{k \ge 4} \frac{1}{1 - x^k}.$$

The same holds if the parts of $y$ may be taken in any order: the necessary direction never used the order, and the decreasing order already works. It also settles the page's second comment (no integer $b$ makes every $b$-based partial alternating sum exceed 1), which is the same statement with $b = c_1$; the program's range $1 \le b \le \max y$ covers $b = 2 + D_M \le y_1 - 2$.

## How it was checked

1. `c.py` (Python): brute force over every partition of $n \le 45$ and every $b$, plus every ordering of the parts for $n \le 12$ (`multiset_permutations`). No mismatch with "least part < 4", and the counts equal the page's 45 terms (`c.out`).
2. `c.gp` (PARI/GP): independent brute force with `forpart` for $n \le 40$, and the generating function above, which reproduces all 45 terms (`c_gp.out`).
