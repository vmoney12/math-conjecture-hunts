# A390795 and A390799 (Zhi-Wei Sun, Nov 2025): each "a(n) = 1 only for" list misses one n

Status: Nov 26, 2026, 23:51 UTC. Each page was read twice between 23:44 and 23:51 UTC; neither mentions 78 (A390795) or 635 (A390799). Nothing posted, nothing sent to the OEIS. This is a slip inside Sun's own checked range, not a failure of either main conjecture.

## Definitions (as on the pages and in their Mathematica programs)

$S = \{m \ge 0 : m = 0 \text{ or } 2m \text{ is practical}\}$, $T = \{0\} \cup \{(p-1)/2 : p \text{ an odd prime}\}$.

- **A390795:** $a(n) = \#\{(t, x, y, z) : n = t^4 + x^2 + 2y^2 + 3z^2,\ t \in T,\ x, y, z \in S\}$. Comment: "It seems that a(n) = 1 only for n = 0, 26, 74, 123, 251, 2714, 3707, 4047."
- **A390799:** $a(n) = \#\{(t, s, u, v) : n = t^4 + 2s^2 + u^2 + 3v^2,\ t, s \in T,\ u \in S,\ u > 0,\ v \in S\}$ (the page writes $(p-1)^4/16 + (q-1)^2/2$). Comment: "It seems that a(n) = 1 only for n = 1, 2, 3, 8, 11, 26, 42, 56, 74, 123, 139, 161, 203, 314, 363, 1003."

The pages' programs use the standard Stewart-Sierpinski practicality test and allow 0 in $S$, the same as here.

## What fails

$$a_{\text{A390795}}(78) = 1: \quad 78 = 0^4 + 8^2 + 2\cdot 1^2 + 3\cdot 2^2 .$$

The other nine ways to write 78 as $t^4 + x^2 + 2y^2 + 3z^2$ ($t \in T$) all use 5 or 7, and $2\cdot 5 = 10$, $2\cdot 7 = 14$ are not practical.

$$a_{\text{A390799}}(635) = 1: \quad 635 = 0^4 + 2\cdot 1^2 + 21^2 + 3\cdot 8^2 \quad (q = 3,\ 2\cdot 21 = 42 \text{ and } 2\cdot 8 = 16 \text{ practical}).$$

The other seven ways (with $t, s \in T$ but $u, v$ unrestricted) use 5, 7, 11 or 13, none in $S$.

Up to $2\cdot 10^5$ (the pages' range) these are the only differences: every other listed n has $a(n) = 1$, and no unlisted n does.

## How it was checked

1. `p.c` (C): count arrays for the binary part, then all $t^4 + 3z^2$ (or $t^4 + 2s^2$) shifts. Reproduces the first 40 DATA terms of both pages. Its lists for $n \le 2\cdot 10^5$ are Sun's lists plus 78 (A390795) and plus 635 (A390799).
2. `tog.py` (Python, numpy convolutions, practicality by subset sums of divisors): same two lists for $n \le 5000$. It also tries adding or removing each single element $e \le 71$ from $S$; no such change gives Sun's lists, so this is not a different reading of $S$.
3. `chk.py` (Python, brute force with sympy): lists every representation of 78 and 635, restricted and unrestricted (`chk.out`).

## Main conjectures

Both conjectures ($a(n) > 0$) hold to $10^9$: no zero, and no $n$ with $a(n) = 1$, on $2\cdot 10^5 < n \le 10^9$ (`m1_1e9.out`, `m2_1e9.out`, Nov 27 00:01 UTC). So each list, with 78 or 635 added, is complete to $10^9$.
