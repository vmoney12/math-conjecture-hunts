# A263107: $a(4{,}451{,}211) = 0$, so Sun's conjecture "$a(n) > 0$ for all $n > 0$" is false

**Status as of Nov 26, 2026 (09:50 UTC):** counterexample. Not posted anywhere.

$a(n)$ is the number of ordered pairs $(k, m)$ with $k, m > 0$ and
$$n = \pi(k^2/2) + \pi(3m^2/2),$$
where $\pi(x)$ counts primes $\le x$ (so $\pi(k^2/2) = \pi(\lfloor k^2/2 \rfloor)$). The page (re-read fresh Nov 26, about 09:45 UTC) says:

> Conjecture: a(n) > 0 for all n > 0.

It says this was verified for $n \le 3\cdot10^5$ (Zhi-Wei Sun, Oct 09 2015), and that "it seems" $a(n) = 1$ only for 21 listed values up to 100407. No comment on the page is dated after 2015, and nothing on it mentions a zero.

## The counterexample

$a(4451211) = 0$. Any pair needs $\pi(k^2/2) \le n$ and $\pi(3m^2/2) \le n$, and both only grow, so it is enough to try $k \le 12733$ and $m \le 7352$ (there both prime counts already exceed $n$). None of those pairs sums to 4,451,211.

It misses by one: $n - 1$ is hit by $k = 614$, $m = 7105$,
$$\pi(188{,}498) + \pi(75{,}721{,}537) = 17{,}040 + 4{,}434{,}170 = 4{,}451{,}210,$$
and the neighbours have $a(4451210) = 17$ and $a(4451212) = 8$.

Up to $10^9$ there are five zeros: 4,451,211, 17,229,858, 47,405,314, 335,044,761 and 818,076,757. All five are confirmed by the separate code below, and each misses by one in the same way.

## The "a(n) = 1 only for" list is also incomplete

Up to $10^9$ there are 101 values $n > 1$ with $a(n) = 1$, against 20 on the page (21 counting $n = 1$). The new ones start 158639, 170802, 204979, 216197 and end 899851780. The page words this one as an observation ("it seems"), not as the conjecture. Full list in `hr1e9.out`.

## Where this sits

This is one of Sun's Oct 2015 family of "$\pi(f(k)) + \pi(g(m))$" conjectures. Three siblings (A263001, A262995, A263100) were refuted in 2026 by Tom Adamczewski (arXiv:2608.11941, Epoch AI's "OEIS Open" paper) and Neal Patel (patel.codes); `sg.c` reproduces their values. Neither source names A263107, as far as I read them, and Epoch's per-run results list is robots-blocked, so I couldn't check whether one of its runs touched it. A263020 fails the same way (oeis/A263020-counterexample/).

## Checks

- `sg.c` (libprimesieve, cache-blocked count of all pairs): every $n \le 10^9$ (`hr1e9.out`, 2.4 minutes). It reproduces the page's DATA and its 21-value list.
- `v4.py` (separate code: numpy segmented sieve, no primesieve or PARI): $a(4451211) = 0$, $a(4451210) = 17$, $a(4451212) = 8$, $a(17229858) = 0$, $a(47405314) = 0$, and $a = 1$ for 158639 and 170802 with one pair each (`v4_hr_small.out`); $a(335044761) = 0$ and $a(818076757) = 0$ with a sieve to $1.94\cdot10^{10}$ (`v4_hr_big.out`). It reproduces the page's first 30 terms.
- PARI's `primepi` agrees on every prime count in the near misses: $\pi(188498) = 17040$ and $\pi(75721537) = 4434170$ (sum $n - 1$ for 4,451,211); $\pi(34322) = 3668$ and $\pi(319039584) = 17226189$ (sum $n - 1$ for 17,229,858); $\pi(142044) = 13188$ and $\pi(928521600) = 47392125$ (sum $n - 1$ for 47,405,314).
- Not checked in Lean.
