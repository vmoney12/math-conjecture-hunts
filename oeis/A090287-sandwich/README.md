# A090287: Wu's Conjecture 2 is false

**Status as of Nov 26, 2026 (00:56 UTC):** A090287 is "Smallest prime obtained by sandwiching $n$ between a number with identical digits, or 0 if no such prime exists." Its original conjecture (zeros only at even-length palindromes) was refuted by Chai Wah Wu in 2015 ($a(231) = a(420) = 0$). In the same work, arXiv:1503.08883 (v2, Oct 2015), Wu replaced it with

> **Conjecture 2.** If $n$ is not a multiple of 11 with an even number of digits and $a(n) = 0$, then $n$ is a multiple of 3.

Wu found 4919 such $n \le 10^7$ with $a(n) = 0$, all multiples of 3. Searches found no later paper that settles it. Kaper and Stuffelbeam (J. Integer Seq. 20, 2017, "The Composite Two-Step") and Grantham, Jarnicki, Rickert and Wagon (Amer. Math. Monthly 2014) study one fixed pair of digits at a time and do not mention this conjecture; a zero of $a(n)$ needs all digits at once.

## The claim

With $k$ the number of digits of $n$ and $R_m = (10^m-1)/9$, the sandwiches are

$$f(d,m,n) = d\,R_m\,10^{k+m} + n\,10^m + d\,R_m,\qquad 1\le d\le 9,\ m\ge 1,$$

the digit $d$ written $m$ times, then $n$, then $d$ written $m$ times. $a(n) = 0$ means every $f(d,m,n)$ is composite.

## Counterexample

$$n = 1000005003195499$$

(16 digits, $n \equiv 1 \pmod 3$, $n \equiv 4 \pmod{11}$). Every $f(d,m,n)$ is composite, so $a(n) = 0$, but $3 \nmid n$ and $11 \nmid n$. This contradicts Conjecture 2 under any reading of its hypothesis.

A second example, 41 digits with $11 \mid n$ and an odd number of digits, is in `second-example-41-digits/` (covering of period 36 with the moduli 3, 7, 11, 13, 19, 37, 9901, 52579, 333667, 999999000001).

## Proof (a covering set with period 24)

1. If $d \in \{2,4,5,6,8\}$, $f(d,m,n)$ ends in the digit $d$, so it is divisible by 2 or 5 and larger than it. Only $d \in \{1,3,7,9\}$ remain.
2. Mod 3: $10 \equiv 1$ and $R_m \equiv m$, so $f \equiv 2dm + n \equiv 2dm + 1$. For $d \in \{1,7\}$ this is $0$ when $m \equiv 1 \pmod 3$.
3. For a prime $p \nmid 30$, put $x = 10^m$ and $c = 10^{k} = 10^{16}$. Then
$$f \equiv \tfrac{d}{9}(x-1)(c\,x+1) + n\,x \pmod p,$$
which depends only on $m \bmod \mathrm{ord}_{10}(p)$. The primes used are $7, 13, 37, 73, 101, 137$, with orders $6, 6, 3, 8, 4, 8$, all dividing 24.
4. `cover.txt` lists, for each modulus, $n$ modulo it and the classes $(d, m)$ it kills. Together with step 2 they cover every $d \in \{1,3,7,9\}$ and every $m \bmod 24$. For example, $101 \mid n$ kills every even $m$ (there $x \equiv \pm 1$ and $c \equiv 1$, so the first term has the factor $x^2 - 1 \equiv 0$), $37 \mid n$ kills $3 \mid m$, and $7 \mid n$ kills $d = 7$ for all $m$.
5. Each $f(d,m,n) > 10^{16} > 137$, so the dividing modulus is a proper divisor.

Since $3 \mid 24$ and every order divides 24, checking $m = 1, \dots, 24$ proves it for all $m$. The same residues give infinitely many counterexamples: every $n \equiv$ these residues modulo $3\cdot 7\cdot 13\cdot 37\cdot 73\cdot 101\cdot 137 = 10203030201$ with $k \equiv 16 \pmod{24}$ digits works (801,901 of them have 16 digits and $11 \nmid n$).

## How it was found and checked

- `cover_sand.py` writes the covering problem for period $L$ and digit count $k$ as SAT (one residue of $n$ per prime, every cell $(d, m \bmod L)$ covered, $n \not\equiv 0 \pmod 3$, and $n \not\equiv 0 \pmod{11}$ when asked) and solves it with CaDiCaL through PySAT, then drops moduli that aren't needed. Primes come from factoring $\Phi_j(10)$ (`fac.out`). $L = 24$, $k = 16$ is solved in under a second (`covering_L24_k16.txt`). A quick scan ($L \le 72$, $k \le 15$, greedy pruning) found no covering small enough for $n$ of 15 digits or fewer; that is not a proof that 16 digits is the minimum.
- Check 1, `verify.gp` (PARI/GP): the moduli are prime, each order divides 24, and every $f(d,m,n)$ with $d \in \{1,3,7,9\}$, $1 \le m \le 24$ has a smaller divisor in the list. Result: 0 uncovered.
- Check 2, `verify2.py` (Python + gmpy2): builds every sandwich as a decimal string for $d = 1..9$, $m = 1..2000$ and tests it against the moduli (or its last digit for $d$ even or 5). Result: 0 uncovered.
- Spot check: sympy factors $f(d,m,n)$ for $d \in \{1,3,7,9\}$, $m \le 3$; each has one of the listed primes.
- Not checked in Lean.

Run from this folder: `gp -q verify.gp` and `python3 verify2.py 2000`.
