# A263100, part (iii): $4{,}758{,}912$ is not $\pi(k^2/2) + \pi((m^2+1)/2)$

**Status as of Nov 26, 2026 (10:03 UTC):** counterexample to part (iii) of Sun's conjecture. Not posted anywhere.

The page (re-read fresh Nov 26, about 09:50 UTC) gives Zhi-Wei Sun's conjecture of Oct 09 2015. Part (i) is about the sequence itself and was already refuted by Neal Patel ($a(15293) = 1$, comment on the page dated Oct 23 2026). The other two parts are:

> (ii) Any integer n > 0 can be written as pi(k^2) + pi((m^2+1)/2) with k and m positive integers.
>
> (iii) Each n = 1,2,3,... can be written as pi(k^2/2) + pi((m^2+1)/2) with k and m positive integers.

The page gives no search bound for (ii) or (iii). Patel's write-up says "The separate conjectures (ii) and (iii) are not addressed here." Here $\pi(x)$ counts primes $\le x$, so $\pi(k^2/2) = \pi(\lfloor k^2/2\rfloor)$ and $\pi((m^2+1)/2) = \pi(\lfloor (m^2+1)/2 \rfloor)$.

## The counterexample to (iii)

$n = 4{,}758{,}912$ has no representation. Both terms only grow with $k$ and $m$, and both already exceed $n$ at $k = m = 13191$ (argument about $8.7\cdot10^7$), so trying every $k, m \le 13191$ is complete. No pair works.

It misses by one: $k = 13$, $m = 12777$ give
$$\pi(84) + \pi(81{,}625{,}865) = 23 + 4{,}758{,}888 = 4{,}758{,}911,$$
and $k = 14$ with the same $m$ gives $25 + 4{,}758{,}888 = 4{,}758{,}913$. The neighbours have 26 and 35 representations.

Up to $10^9$ there are four such $n$: 4,758,912, 227,161,750, 357,573,535 and 939,623,426. Each misses by one in the same way.

## Part (ii) holds to $10^9$

Every $n \le 10^9$ is $\pi(k^2) + \pi((m^2+1)/2)$ (`su1e9.out`). The fewest representations is 1, for $n = 2, 14, 5086$ and $188{,}536{,}805$.

## Checks

- `sg.c` (libprimesieve, cache-blocked count of all ordered pairs): every $n \le 10^9$ for both forms (`hu1e9.out` for (iii), `su1e9.out` for (ii)).
- `v4.py` (separate code: numpy segmented sieve, no primesieve or PARI): 0 representations for 4,758,912 with 26 and 35 for its neighbours (`v4_hu_4758912.out`), and 0 for 227,161,750 and 357,573,535 (`v4_hu_227161750_357573535.out`, sieve to $8.2\cdot10^9$). 0 for 939,623,426 as well (`v4_hu_939623426.out`, sieve to $2.24\cdot10^{10}$), closest $k = 1431$, $m = 206697$.
- PARI's `primepi` agrees on every prime count in the near misses: $\pi(84) = 23$, $\pi(98) = 25$, $\pi(81625865) = 4758888$; $\pi(738112) = 59388$ and $\pi(4824762912) = 227102361$ (sum one short of 227,161,750); $\pi(76050) = 7488$ and $\pi(7767190885) = 357566046$ (sum one short of 357,573,535); $\pi(1023880) = 80258$ and $\pi(21361824905) = 939543169$ (sum one over 939,623,426).
- Not checked in Lean.
