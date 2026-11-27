# A228624: Sun's two Hankel-determinant conjectures hold to n = 100,000

**Status as of Nov 26, 2026 (07:23 UTC):** not a counterexample. Held for the morning update.

A228624 is $a(n) = \det\big([\,i + j \text{ is a square}\,]\big)_{1 \le i,j \le n}$. The page (re-read fresh Nov 26) says:

> Conjecture: a(n) is nonzero for any n > 21.
>
> Zhi-Wei Sun also made the following similar conjecture: Let A(n) be the n X n determinant with (i,j)-entry equal to 1 or 0 according as i + j is a cube or not. Then A(n) is nonzero for any n > 176.

The page shows 60 terms, has no b-file and states no search bound.

## Result

Both hold for every $n \le 100{,}000$:

- squares: $a(n) \ne 0$ for $21 < n \le 100{,}000$; the zeros below are exactly $n = 1, 2, 4, 6, 7, 11, 14, 15, 21$, matching the page.
- cubes: $A(n) \ne 0$ for $176 < n \le 100{,}000$; there are 126 zeros up to 176 and none after.

## Method

The matrix is a Hankel matrix $H_n = (s_{i+j})_{0 \le i,j < n}$ with $s_t = [\,t+2$ is a square (or cube)$\,]$. Over a field, $\det H_n \ne 0$ exactly when the Berlekamp–Massey linear-complexity profile of $s_0, s_1, \dots$ takes the value $n$. So one Berlekamp–Massey pass over $s_0,\dots,s_{2N-2}$ mod $p$ decides every $n \le N$ at once (`bm.c`, about 2.5 minutes for $N = 100{,}000$).

A determinant that is nonzero mod $p$ is nonzero as an integer, so each "nonzero" here is rigorous. It was run mod $p = 10^9+7$ and mod $p = 998{,}244{,}353$, with identical results (`bm_*.out`).

## Checks

- `bm.c direct` (Gaussian elimination mod $p$, separate code) agrees with the Berlekamp–Massey output for every $n$ it was run on, for both squares and cubes.
- `spot.gp` (PARI `matdet` mod $10^9+7$, independent code): nonzero at $n = 22, 176, 177, 500, 1000, 1777, 2000$ for squares and $n = 177, 500, 1000, 1777, 2000$ for cubes; zero at square $n = 21$ and cube $n = 21, 22, 176$, as expected. Square $n = 22$ gives 1, matching the page's $a(22) = 1$.
- Not checked in Lean.
