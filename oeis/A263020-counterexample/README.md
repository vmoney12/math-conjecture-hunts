# A263020: $a(2{,}933{,}100) = 0$, so Sun's conjecture "$a(n) > 0$ for all $n > 1$" is false

**Status as of Nov 26, 2026 (09:50 UTC):** counterexample. Not posted anywhere.

$a(n)$ is the number of ordered pairs $(k, m)$ with $k, m > 0$ and
$$n = \pi\Big(\frac{k(k+1)}{2}\Big) + \pi\Big(\frac{m(3m-1)}{2}\Big),$$
a prime count of a triangular number plus a prime count of a pentagonal number. The page (re-read fresh Nov 26, about 09:45 UTC) says:

> Conjecture: a(n) > 0 for all n > 1.

It says this was verified for $n \le 3\cdot10^5$ (Zhi-Wei Sun, Oct 07 2015), and that "it seems" $a(n) = 1$ only for 28 listed values up to 99868. No comment on the page is dated after 2015, and nothing on it mentions a zero.

## The counterexample

$a(2933100) = 0$. Write $T_k = k(k+1)/2$ and $P_m = m(3m-1)/2$. Any pair needs $\pi(T_k) \le n$ and $\pi(P_m) \le n$, and $\pi(T_k)$, $\pi(P_m)$ only grow, so it is enough to try $k \le 10210$ and $m \le 5895$ (there $\pi(T_{10210}) = \pi(52{,}127{,}155) = 3{,}121{,}006 > n$). None of those pairs sums to 2,933,100.

It misses by one: $n - 1$ is hit by $k = 875$, $m = 5670$,
$$\pi(383{,}250) + \pi(48{,}220{,}515) = 32{,}542 + 2{,}900{,}557 = 2{,}933{,}099,$$
and the neighbours have $a(2933099) = 17$ and $a(2933101) = 20$.

The search to $10^9$ found one more zero: $a(127857339) = 0$ (closest is $k = 2508$, $m = 41905$, giving $226{,}586 + 127{,}630{,}752 = 127{,}857{,}338$; neighbours 20 and 12). For $1 < n \le 10^9$ those are the only two.

## The "a(n) = 1 only for" list is also incomplete

Up to $10^9$ there are 91 values $n > 1$ with $a(n) = 1$: the page's 28, and 63 more, starting 116212, 135936, 282828, 327744, ... and ending 803872720. The page words this one as an observation ("it seems"), not as the conjecture. Full list in `tp1e9.out`.

## Where this sits

Sun posted a family of these "$\pi(f(k)) + \pi(g(m))$" conjectures in Oct 2015. In 2026 Tom Adamczewski (arXiv:2608.11941, Epoch AI's "OEIS Open" paper) and Neal Patel (patel.codes) refuted three siblings (A263001, A262995, A263100); `sg.c` reproduces their values. Neither source names A263020, as far as I read them, and Epoch's per-run results list is robots-blocked, so I couldn't check whether one of its runs touched it. The companion A262999 failed in its "$a(n) = 1$" half (oeis/A262999-counterexample/), and A263107 fails the same way as this one (oeis/A263107-counterexample/).

## Checks

- `sg.c` (libprimesieve, cache-blocked count of all pairs): every $n \le 10^9$ (`tp1e9.out`, 2.4 minutes). It reproduces the page's DATA and its 28-value list.
- `v4.py` (separate code: numpy segmented sieve, no primesieve or PARI): $a(2933100) = 0$, $a(2933099) = 17$, $a(2933101) = 20$ (`v4_tp_2933100.out`), and $a(127857339) = 0$, neighbours 20 and 12 (`v4_tp_127857339.out`, sieve to $2.78\cdot10^9$). It reproduces the page's first 30 terms.
- `v.py` (a third sieve, pure Python): every $a(n)$ for $n \le 10^6$, with the unique pair for each $a(n) = 1$ (`v_1e6.out`).
- PARI's `primepi` agrees on $\pi(383250) = 32542$, $\pi(48220515) = 2900557$, $\pi(52127155) = 3121006$, $\pi(3146286) = 226586$ and $\pi(2634022585) = 127630752$.
- Not checked in Lean.
