# A073023: Cloitre's bound fails just past its threshold (n = 102, 105, 106, 108)

**Status as of Nov 26, 2026 (03:41 UTC):** A073023 (Benoit Cloitre, 2002) counts the $x$ with $1 \le x \le n$ and $n^x \equiv 1 \pmod{x}$. Its only formula line reads

> Conjecture: for n>100, Sum_{k=1..n} a(k) > n^(3/2).

The page (read Nov 26, last edited Nov 2024) lists 88 terms and has no comments. Searches found nothing else on it.

## Counterexample

With $S(n) = \sum_{k \le n} a(k)$:

| $n$ | $S(n)$ | $n^{3/2}$ |
|---|---|---|
| 102 | 1025 | 1030.1 |
| 105 | 1073 | 1075.9 |
| 106 | 1090 | 1091.3 |
| 108 | 1118 | 1122.4 |

These are the only failures with $100 < n \le 30000$. So the bound is false as stated, but holds with the threshold moved to $n > 108$, at least up to 30000, and $S(n)/n^{3/2}$ keeps rising there (1.23 at 2000, 1.43 at 30000). This is a slip in the threshold, not a failure of the growth rate.

## Checks

- `chk.gp` (PARI/GP): the page's own program, `a(n)=sum(i=1,n,if((n^i-1)%i,0,1))`, in exact integers. It matches all 88 terms on the page and finds exactly these four $n$ in $(100, 400]$.
- `s2.c` (C, separate code): modular exponentiation, skipping $x$ with $\gcd(x, n) > 1$ (those can never satisfy the congruence). It lists every $n$ in $(100, 30000]$ with $S(n) \le n^{3/2}$: the same four.

Run from this folder: `gp -q chk.gp` and `gcc -O2 -o s2 s2.c -lm && ./s2 30000`.
