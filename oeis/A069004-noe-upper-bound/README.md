# A069004: Noe's bound $a(n) \le \pi(n)$ is false

**Status as of Nov 26, 2026 (02:08 UTC):** A069004 is "Number of times $n^2 + s^2$ is prime for positive integers $s < n$." A comment by T. D. Noe (Feb 26 2007) reads

> Stronger conjecture: Let pi(n) be the prime counting function (A000720). Then pi(n) >= a(n) >= pi(n)/5 for n>1, with the following equalities: pi(2)=a(2), pi(10)=a(10) and a(12)=pi(12)/5.

The page gives no range where it was checked, and no later comment mentions it (the post-2007 lines are Ordowski's 2017 comments about records, $\varphi(n)$ bounds and $O(n/\log n)$, plus two programs). Searches found nothing else on it. The weaker conjecture on the page, $a(n) > 0$ for $n > 1$, is not affected.

**Caveat (Nov 26, 04:10 UTC):** this conjecture (the two-sided bound $\pi(n) \ge a(n) \ge \pi(n)/5$) is one of the 492 in Epoch AI's "OEIS Open" benchmark (Adamczewski, arXiv:2608.11941, Aug 2026; list in github.com/epoch-research/LeanOpenProblems-results, metadata/oeis/conjectures.json, entry oeis_a069004_conjecture_2). The paper's Table 1 (the 100 costliest of its solves) doesn't include A069004, and the OEIS page shows no refutation, but I couldn't see the per-run results, so a model may already have found a counterexample there.

## Counterexample

$$n = 512720 = 2^4\cdot 5\cdot 13\cdot 17\cdot 29:\qquad a(n) = 42666 > 42493 = \pi(n).$$

Others: $544765 = 5\cdot13\cdot17^2\cdot29$ ($45365 > 44930$), $640900 = 2^2\cdot5^2\cdot13\cdot17\cdot29$ ($52368 > 52140$), $801125 = 5^3\cdot13\cdot17\cdot29$ ($64619 > 64046$), and $1185665 = 5\cdot13\cdot17\cdot29\cdot37$ ($95551 > 91910$, about 4% over).

## Why it fails

By the Bateman–Horn heuristic for $f(s) = s^2 + n^2$,
$$a(n) \approx C\,F(n)\sum_{s<n}\frac{1}{\log(n^2+s^2)},\qquad F(n) = \prod_{\substack{p \mid n\\ p\equiv 1\ (4)}}\frac{p-1}{p-2}\ \prod_{\substack{p \mid n\\ p\equiv 3\ (4)}}\Bigl(1-\frac1p\Bigr),$$
with $C = 1.3728\ldots$, the Hardy–Littlewood constant for $s^2 + 1$. A prime $p \equiv 1 \pmod 4$ that divides $n$ removes the two residues of $s$ where $p \mid n^2 + s^2$, and a prime $p \equiv 3 \pmod 4$ that divides $n$ adds one. Since the sum is about $n/(2\log n)$, the ratio $a(n)/\pi(n)$ is about $0.69\,F(n)$ for large $n$, and $F$ is unbounded along products of primes $\equiv 1 \pmod 4$. So $n$ built from 5, 13, 17, 29, … pushes $a(n)$ past $\pi(n)$. Across the 436 values computed below, actual/predicted stayed between 0.983 and 1.018.

This also suggests that Noe's other remark, that $a(n)/\pi(n)$ stays between two positive constants, fails in the long run (the ratio should grow like $\log\log n$ on these $n$, and fall toward 0 on products of primes $\equiv 3 \pmod 4$). That part is heuristic only. The lower bound $a(n) \ge \pi(n)/5$ was not refuted.

## Is 512720 the smallest?

Probably, but it isn't proved.
- Every $n \le 20000$ was computed exactly (`small.py`): no $a(n) > \pi(n)$, largest ratio for $n > 10$ is $0.954$ at $n = 18785$.
- For $20000 < n < 512720$, the 253 values of $n$ whose predicted ratio is at least 0.94 were computed exactly (`screen.py`, `run.py`, results in `search-candidates.txt`). None exceeds $\pi(n)$. The largest is $0.9986$ at $n = 256360 = 2^3\cdot5\cdot13\cdot17\cdot29$. Any other $n$ would need to beat its prediction by more than 6%, about 16 standard deviations of the observed error.

## Checks

- `verify.gp` (PARI/GP): checks the page's first 25 terms, then computes $a(n)$ (PARI's `isprime` proves primality at this size) and `primepi(n)` for all five values. All five give $a(n) > \pi(n)$.
- `verify2.py` (Python + gmpy2, separate code): its own count with 50-round Miller–Rabin and its own sieve for $\pi(n)$. `python3 verify2.py 512720 1185665` gives the same numbers.
- Not checked in Lean.

Run from this folder: `gp -q verify.gp` and `python3 verify2.py 512720`.
