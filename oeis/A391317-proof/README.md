# A391317 (Felix Huber, Dec 2025): every term is abundant, a short proof

Status: Nov 27, 2026, 00:08 UTC. The page (read Nov 27 about 00:06 UTC) says "This sequence is conjectured to be a subsequence of A005101" (the abundant numbers). Nothing posted, nothing sent to the OEIS.

## The sequence

$w_n$ is the $n$-th weird number (A006037: abundant, and no set of proper divisors sums to it). $a(n)$ is the least $k > 0$ such that some set of proper divisors of $k$ sums to $w_n$.

## Claim

$a(n) < w_n$ and $a(n)$ is abundant, for every $n$. In fact $a(n) \le 15\cdot 2^j$, where $15\cdot 2^j$ is the one number of that form in $[w_n/2,\ w_n)$ (for $w_n \ge 836$).

## Proof

1. If a set of proper divisors of $k$ sums to $w$, then $\sigma(k) - k \ge w$.
2. Let $k = 15\cdot 2^j$ with $j \ge 3$. Then $k$ is practical (Stewart-Sierpiński: $3 \le 1 + \sigma(2^j)$ and $5 \le 1 + \sigma(3\cdot 2^j)$). For a practical number every divisor is at most 1 plus the sum of the smaller ones (otherwise that sum plus 1 would not be a sum of distinct divisors). Dropping the last divisor $k$ keeps this chain condition, so every integer $m \le \sigma(k) - k$ is a sum of distinct proper divisors of $k$.
3. $\sigma(k) - k = 24\,(2^{j+1} - 1) - 15\cdot 2^j = 33\cdot 2^j - 24 \ge 30\cdot 2^j = 2k$ for $j \ge 3$.
4. Every weird number other than 70 is at least 836. For $w \ge 240$ the interval $[w/2, w)$ contains exactly one $k = 15\cdot 2^j$, and $k \ge 120$, so $j \ge 3$. Then $\sigma(k) - k \ge 2k \ge w$, and by step 2 some proper divisors of $k$ sum to $w$. Hence $a(n) \le k < w$.
5. By step 1, $\sigma(a(n)) - a(n) \ge w > a(n)$, so $\sigma(a(n)) > 2a(n)$: $a(n)$ is abundant.
6. $w_1 = 70$: $a(1) = 48$ and $\sigma(48) = 124 > 96$.

## Check

`w.py` (sympy divisors, subset sums by a bitset) finds the first 45 weird numbers (70 to 24430), computes $a(n)$ for each, and confirms $a(n) < w_n$, $a(n)$ abundant, and the bound in step 4. Its first 13 terms are the page's (48, 420, 1680, 2520, 3120, 3360, 3780, 4200, 4200, 4320, 4620, 4620, 4680); the later DATA terms were read second-hand and their positions were not checked against the page.
