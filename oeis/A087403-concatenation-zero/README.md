# A087403: Firoozbakht's conjecture is false ($a(360) = 0$)

**Status as of Nov 26, 2026 (02:29 UTC):** A087403 is "smallest prime of the form $10K(n) + 1$, where $K$ is a number obtained by concatenation of $n$ with itself ... or 0 if no such prime exists" (Amarnath Murthy). The data ($a(1) = 11$, $a(2) = 2221$) shows that $K$ may be $n$ written $j \ge 1$ times. Write
$$N_j(n) = 10\cdot(\underbrace{n\,n\cdots n}_{j\ \text{copies}}) + 1 .$$
The first conjecture on the page ("No term is zero") was refuted by Firoozbakht (A086766, Jan 2015), who proved $a(10^m) = 0$ for $2 \le m \le 275$. The same comment, on A087403 and on A086766, then says

> Conjecture: If n is not of the form 10^m then a(n) is nonzero.

Both pages, read Nov 26, still state it, and no comment on either names a zero at any other $n$. Derek Orr's table on A086766 (Oct 2014) lists $a(360)$ as "$> 10000$" (no prime found up to 10000 copies) and already notes that $13$ divides $N_j(360)$ for odd $j$. That table does not settle $360$, which leaves the even $j$ open. Searches found nothing else on it. Firoozbakht's conjecture implies $a(360)$ is a finite number above 10000. It is actually 0.

## Counterexample

$$a(360) = 0:\quad N_j(360) = 3603\ldots6036\,01 \text{ is composite for every } j \ge 1.$$

### Proof

With $x = 1000$, $K = 360\,(x^j - 1)/(x - 1)$, so
$$999\,N_j = 3600\cdot 1000^j - 2601 = 3600\cdot 1000^j - 51^2 .$$

- **Odd $j$:** $1000 \equiv -1 \pmod{13}$ (since $13 \mid 1001$), so $999\,N_j \equiv -3600 - 2601 = -6201 = -13\cdot 477 \equiv 0 \pmod{13}$. As $13 \nmid 999$, $13 \mid N_j$, and $N_j \ge N_1 = 3601 > 13$.
- **Even $j = 2i$:** $3600\cdot 1000^{2i} = (60\cdot 1000^i)^2$, so
$$999\,N_{2i} = (60\cdot 1000^i - 51)(60\cdot 1000^i + 51) = A\,B,\qquad A,\,B \ge 59949 > 999 .$$
If $N_{2i}$ were prime it would divide $A$ or $B$; if $N_{2i} \mid A$ then $B = 999 N_{2i}/A \le 999$, a contradiction, and likewise for $B$.

Examples: $N_1 = 3601 = 13\cdot 277$, $N_2 = 3603601 = 541\cdot 6661$, $N_3 = 13\cdot 277200277$.

## More zeros that are not powers of 10

- **$n = 1010$**, the shortest proof: $1010$ written $j$ times is $10$ written $2j$ times, and $N_j(1010) = (10^{4j+2} - 1)/99 = R_{2j+1}\cdot\dfrac{10^{2j+1} + 1}{11}$, where $R_k = (10^k - 1)/9$. Both factors exceed 1. ($a(10) = 101$ is nonzero only because of the single copy.) The same holds for $n = 10$ written $r \ge 2$ times.
- **Even digit count $d$:** whenever $10n = s^2$ and $10n - 10^d + 1 = t^2$, every $N_j$ factors through $(10^d - 1)N_j = (s\cdot 10^{dj/2} - t)(s\cdot 10^{dj/2} + t)$, with both factors $> 10^d - 1$ unless $n$ is a power of 10. Examples: $104040$ ($s = 1020$, $t = 201$), $163840$, $190440$, $256000$, $424360$, $519840$, $750760$ (6 digits), $17742240$, $48224160$ (8 digits), $1040808040$, $3991204840$ (10 digits).
- Any $n$ written $r$ times, for $n$ above.

## Is 360 the smallest?

It is the smallest that can be proved zero by congruences and algebraic factors, but not proved smallest outright.
- For $j \equiv 0 \pmod L$ no covering congruence can work: $N_j \equiv 1 \pmod p$ for every prime $p \nmid 10(10^d - 1)$ with $\mathrm{ord}_p(10^d) \mid L$, and $N_j \equiv 10nj + 1 \equiv 1 \pmod p$ for $p \mid 10^d - 1$ once $p \mid j$. So those $j$ need an algebraic factorization of $10n\,Y^k - c$, $c = 10n - 10^d + 1$, which needs $10n/c$ to be a $k$-th power in $\mathbb{Q}$. For $n < 20000$ that happens only for $n = 10, 100, 360, 1000, 1010, 10000, 10240$ (`ratpow.py`). So below 360, only $100$ can be proved zero this way.
- For $n < 360$, a search for a probable prime with $j \le 600$ (`small.py`) left 47, 67, 100, 107, 114, 124, 142, 197, 219, 232, 256, 295, 298, 308, 355. Orr's table gives values between 1000 and 10000 for 107, 114, 256, 295, leaves out 124 and 298 (so he found a prime with at most 1000 copies), and has "$> 10000$" for the rest. Whether one of them is a zero by accident is open, and heuristically unlikely.

## Checks

- `verify.gp` (PARI/GP): checks the formula against the page's terms and the decimal digits, the identity $999N_j = 3600\cdot1000^j - 2601$, the factor 13 for odd $j$ and the factorization for even $j$, for $j \le 2000$. It does the same for $1010$ and $104040$.
- `verify2.py` (Python + gmpy2, separate code): builds each $N_j$ as a decimal string and finds an explicit proper factor for $j \le 2000$ for all three $n$. It also finds no probable prime among $N_j(360)$, $j \le 300$.
- Search scripts: `alg.py` (square and higher-power structure), `ratpow.py`, `oddcover.py`, `small.py`.
- Not checked in Lean.

Run from this folder: `gp -q verify.gp` and `python3 verify2.py 2000`.
