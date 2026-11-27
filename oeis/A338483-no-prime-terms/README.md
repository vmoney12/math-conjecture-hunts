# A338483: no prime term is greater than 31

**Status as of Nov 26, 2026 (06:38 UTC).** A338483 (Ivan N. Ianakiev, Oct 2020) is "a(n) is the smallest number having n smaller numbers with the same number of divisors." Its first terms are 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 35, 38, … The page asks, unsigned: "Are there prime terms greater than 31?" Epoch AI's "OEIS Open" list states this as a conjecture: *there is an $n$ with $a(n)$ prime and greater than 31.* The page (read fresh Nov 26) gives no answer, and a web search found none.

**Answer: no.** The prime terms are exactly $3, 5, \dots, 31$. So the Epoch statement is false.

## Proof

Write $d(m)$ for the number of divisors, $\pi(x)$ for the prime count and $C_4(x) = \#\{m \le x : d(m) = 4\}$.

**Step 1: what a prime term needs.** $a(n)$ is the least $m$ such that exactly $n$ numbers below $m$ have $d = d(m)$. If $a(n) = p$ is prime, then $p$ is the $(n+1)$-st prime, so $n = \pi(p-1)$. If $C_4(p-1) \ge n + 1$, the $(n+1)$-st number with four divisors is below $p$ and has exactly $n$ smaller numbers with four divisors, so $a(n) < p$. Hence a prime $p$ is a term only if
$$C_4(p-1) \le \pi(p-1).$$

**Step 2: $C_4(x) > \pi(x)$ for $x \ge 1765$.** Every product $pq$ of primes $p < q$ has $d(pq) = 4$, and different pairs give different products. Counting only $p \le 13$,
$$C_4(x) \ge \sum_{p \le 13} \big(\pi(x/p) - \pi(p)\big).$$
Rosser and Schoenfeld (Illinois J. Math. 6 (1962), Corollary 1) give $\pi(y) > y/\ln y$ for $y \ge 17$ and $\pi(x) < 1.25506\,x/\ln x$ for $x > 1$. For $x \ge 221$ every $x/p \ge 17$, and $\ln(x/p) < \ln x$, so
$$C_4(x) > \frac{x}{\ln x}\sum_{p\le 13}\frac1p - (1+2+3+4+5+6) = 1.34402\ldots\cdot\frac{x}{\ln x} - 21.$$
This exceeds $1.25506\,x/\ln x > \pi(x)$ as soon as $0.08896\ldots\cdot x/\ln x > 21$, which holds for all $x \ge 1765$.

**Step 3: small $x$.** A direct count shows that the only primes $p \le 10^7$ with $C_4(p-1) \le \pi(p-1)$ are $2, 3, 5, \dots, 31$. With Step 2, no prime above 31 meets the condition of Step 1. And $3, \dots, 31$ are terms ($a(1), \dots, a(10)$). $\square$

## Checks

- `r.gp` (PARI/GP): computes $a(n)$ for $n \le 300$ from the definition (matches the page's first 15 terms; prime terms are 3 to 31), finds every prime $p \le 10^7$ with $C_4(p-1) \le \pi(p-1)$, and computes the threshold 1765. On $1800 \le x \le 10^7$ the smallest value of $C_4(x) - \pi(x)$ is 231.
- `check.py` (Python, separate code with its own divisor sieve): the same checks to $2\cdot10^6$, and $a(n)$ for $n \le 2000$. Same results.
- The analytic step uses only the two Rosser–Schoenfeld bounds quoted above. Not checked in Lean.

Run from this folder: `gp -q r.gp` and `python3 -I check.py 2000000`.
