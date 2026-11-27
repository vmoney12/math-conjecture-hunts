# A212496: Sun's three claims hold to 10^10, with a near miss at 1.166·10^12

**Status as of Nov 26, 2026 (07:07 UTC):** not a counterexample. Held for the morning update.

The page (re-read fresh Nov 26) says Zhi-Wei Sun conjectured that
$$b(n) = \sum_{k=1}^{n} \frac{(-1)^{k-\Omega(k)}}{k} < 0 \quad (n \ge 1),$$
verified to $2\cdot10^9$, and "guessed" that $b(n) < -1/\sqrt n$ for $n > 1$ and $b(n) > -\log\log n/\sqrt n$ for $n > 2008$, with no check stated. Write $S(n) = \sqrt n\, b(n)$; the guesses say $-\log\log n < S(n) < -1$.

## What was checked

- **Every $n \le 10^{10}$** (`b.c`, segmented sieve for $\Omega$, long-double running sum; output `b1e10.out`): all three hold. The largest $S$ is $-1.023727$ at $n = 17{,}593{,}752$; the smallest $S + \log\log n$ is $0.002993$ at $n = 2009$, the edge of Sun's range.
- **The window $1.160\cdot10^{12} < n \le 1.172\cdot10^{12}$** (`wb.c`, started from exact values given by `fast.c`; output `window-1.16e12.out`): all three hold. The largest $S$ is $-1.012082$ at $n = 1{,}165{,}833{,}625{,}987$, the closest approach found.

## Why that window

Since $b(n) = -(T(n) + T(n/2))$ with $T(x) = \sum_{k \le x} \lambda(k)/k$, the explicit formula (assuming RH and simple zeros) gives
$$S(x) \approx \frac{1+\sqrt2}{\zeta(1/2)} + 2\,\mathrm{Re}\sum_{\gamma>0} A_\rho\, x^{i\gamma},\qquad A_\rho = -\frac{(1 + 2^{1-\rho})\,\zeta(2\rho)}{\zeta'(\rho)(\rho - 1)},$$
with constant $-1.65317$. With the first 1,460 zeros (`zeros.py`, `ev.py`, `scan.py`), the forecast's highest peak below $10^{15}$ is at $1.1662\cdot10^{12}$ ($-1.045$). The forecast matched `fast.c` to within 0.003 at five points there.

## Further out (heuristic only)

At every peak checked exactly, the forecast's maximum is about 0.03 below the true maximum (17.6 million: forecast $-1.051$, true $-1.024$; 193,624: $-1.103$ vs $-1.067$; 1.166·10^12: $-1.045$ vs $-1.012$), because it leaves out the fine-scale wiggles. Up to $e^{140} \approx 6\cdot10^{60}$ (`scan_34_140.out`) its two highest peaks are $-1.032$ near $1.25\cdot10^{23}$ and $-1.016$ near $7.7\cdot10^{27}$. Adding the usual 0.03, the guess $b(n) < -1/\sqrt n$ very likely fails somewhere around $10^{23}$–$10^{28}$. That's far beyond what can be computed here, and it's a heuristic, not a proof.

## Code

- `fast.c`: exact $b(x)$ in $O(x^{2/3})$ time from $\sum_{k \le y} M_w(y/k)/k = 1$, where $M_w(y) = \sum_{m \le y}\mu(m)/m$ and $T(x) = \sum_d M_w(x/d^2)/d^2$. Takes 7 seconds at $10^{12}$. It agrees with the full sieve at $10^9$ to $1.4\cdot10^{-16}$, and with `wb.c` at every window end to within $2.1\cdot10^{-18}$ (relative $2\cdot10^{-12}$).
- `wb.c`: sieve over a window from a given starting value of $b$.
- Usage: `./fast X`, `./wb X0 X1 B0` (with `B0` from `fast X0`), `./b N`.
