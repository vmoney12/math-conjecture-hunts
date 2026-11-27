# A038098: Sun's conjecture (i) holds up to $10^{19}$, and for every $k \ge 4$ if RH is true

**Status as of Nov 26, 2026 (08:05 UTC):** not a counterexample. This is a partial proof, held for the morning update.

The page (re-read fresh Nov 26) gives Zhi-Wei Sun's conjecture of Oct 17, 2015:

- **(i)** For every integer $k > 2$, the sequence $\pi(n^k)/n^k$ ($n = 2, 3, \dots$) is strictly decreasing.
- **(ii)** The numbers $\pi(n^2)/n^2$ are pairwise distinct, and $\pi(n^2)/n^2 > \pi((n+1)^2)/(n+1)^2$ for all $n > 15646$.

The page doesn't say how far either part was checked.

## Results

Write $x = n^k$ and $y = (n+1)^k$. "The pair $n$" means the claim $\pi(y)/y < \pi(x)/x$.

1. **Direct count, every $n^k \le 10^{10}$, $2 \le k \le 12$** (`p.c`, output `check-1e10.out`): (i) holds. For $k = 2$ the pair fails 147 times, and the last failure is at $n = 15646$, exactly Sun's number. No two values $\pi(n^2)/n^2$ are equal for $n \le 10^5$.
2. **Unconditional, every pair with $(n+1)^k \le 10^{19}$, any $k \ge 3$** (`unc.py`, output `unc.out`): (i) holds. This uses Büthe's computation of $\pi(x)$ against $\mathrm{li}(x)$ up to $10^{19}$.
3. **Assuming RH, every $k \ge 4$** (`rh.py`, output `rh.out`): (i) holds for all $n$. For $k = 3$ it holds for $n \ge 8{,}441{,}272$.
4. **What's left:** $k = 3$ with $2{,}154{,}434 \le n \le 8{,}441{,}271$, i.e. $10^{19} < y \le 6.02\cdot10^{20}$. This gap stays open even under RH, because the known bounds are too weak there. Closing it would take $\pi(n^3)$ for about 6.3 million values of $n$.
5. **Part (ii)**: `k2.c` (libprimesieve) extends the $k = 2$ check to $n \le 10^7$ ($x \le 10^{14}$). That run is in progress; output in `k2_1e7.out` once done.

## The argument

**Lemma.** For $t \ge t_1 = 10.397\ldots$, $\mathrm{li}(t) - t/\ln t \ge t/\ln^2 t$. The difference $\mathrm{li}(t) - t/\ln t - t/\ln^2 t$ has derivative $2/\ln^3 t > 0$ and vanishes at $t_1$.

Since $\frac{d}{dt}\frac{\mathrm{li}(t)}{t} = -\frac{\mathrm{li}(t) - t/\ln t}{t^2}$, for $x \ge t_1$
$$\frac{\mathrm{li}(x)}{x} - \frac{\mathrm{li}(y)}{y} \ \ge\ \int_x^y \frac{dt}{t\ln^2 t} = \frac{1}{\ln x} - \frac{1}{\ln y} = \frac{\ln(1 + 1/n)}{k \ln n\, \ln(n+1)}. \tag{1}$$

**Unconditional range.** Büthe ("An analytic method for bounding $\psi(x)$", Math. Comp. 87 (2018), arXiv:1511.02032, Theorem 2, (1.9) and (1.10)) proved
$$0 < \mathrm{li}(x) - \pi(x) \le \frac{\sqrt x}{\ln x}\Big(1.95 + \frac{3.9}{\ln x} + \frac{19.5}{\ln^2 x}\Big) =: \frac{c(x)\sqrt x}{\ln x}\qquad (2 \le x \le 10^{19}).$$
So $\pi(y) < \mathrm{li}(y)$ and $\pi(x) \ge \mathrm{li}(x) - c(x)\sqrt x/\ln x$, and with (1)
$$\frac{\pi(x)}{x} - \frac{\pi(y)}{y} > \frac{\ln(1+1/n)}{k\ln n\,\ln(n+1)} - \frac{c(x)}{n^{k/2}\, k \ln n}.$$
This is positive when $n^{k/2}\ln(1 + 1/n) > c(n^k)\ln(n+1)$. `unc.py` checks that inequality for every pair with $(n+1)^k \le 10^{19}$. It holds for all of them except $k = 3$, $n \le 126$; $k = 4$, $n \le 6$; $k = 5$, $n \le 3$; and $k = 6$, $n = 2$. Those pairs are covered by the direct count.

**Assuming RH.** Schoenfeld (Math. Comp. 30 (1976)) showed that RH implies $|\pi(t) - \mathrm{li}(t)| < \sqrt t \ln t/(8\pi)$ for $t \ge 2657$. As $\ln t/\sqrt t$ decreases, both errors are at most $\ln x/(8\pi\sqrt x)$ after dividing by $t$, so with (1) the pair holds when
$$R(n,k) := \frac{4\pi\, n^{k/2}\ln(1+1/n)}{k^2 \ln^2 n\,\ln(n+1)} > 1 \quad\text{and}\quad n^k \ge 2657 .$$
`rh.py` shows this covers every pair beyond the direct count when $k \ge 4$:

- $R(n,4) \ge \pi(n - \tfrac12)/(4\ln^3(n+1))$, which increases for $n \ge 20$ and exceeds 1 from $n = 179$.
- $R(n,k+1)/R(n,k) = \sqrt n\,k^2/(k+1)^2 \ge 1$ for $n \ge 4$, $k \ge 3$ (also $n = 3$, $k \ge 4$ and $n = 2$, $k \ge 6$). So $R(n,k) > 1$ for all $k \ge 4$ once $n \ge 179$.
- Below that, $R(n,k) > 1$ was checked directly for $4 \le k \le 12$ beyond the direct count, and for $k = 13$ with $2 \le n \le 179$, which covers all $k \ge 13$.

For $k = 3$, $R(n,3) \ge 4\pi\sqrt n\,(1 - \tfrac1{2n})/(9\ln^3(n+1))$, which increases for $n \ge 403$ and exceeds 1 from $n = 8{,}441{,}272$.

## Checks and limits

- `p.c` (odd-only sieve) gives $\pi(10^{10}) = 455{,}052{,}511$. Its $\pi(n^3)$ values at $n = 432, 862, 1292, 2152$ agree with PARI's `primepi`. `k2.c` (libprimesieve, separate code) reproduces the $k = 2$ results to $n = 10^5$.
- `rh.py` uses 40-digit arithmetic. `unc.py` uses doubles with a $10^{-6}$ margin; the smallest ratio it meets above the threshold is 1.0012.
- I read Büthe's theorem in the arXiv version (v2), not the journal page. Schoenfeld's bound is the standard one (his Corollary 1), but I didn't re-read it here. Not checked in Lean.
