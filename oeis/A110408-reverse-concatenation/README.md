# A110408: the zero conjecture is false ($n = 119$)

**Status as of Nov 26, 2026 (02:57 UTC):** A110408 (Amarnath Murthy, 2005) is "Smallest prime which is the repeated reverse concatenation of n followed by n (ending in n), where n == 1,3,7 or 9 (mod 10), or 0 if no such prime exists." Its terms list $n = 1, 3, 7, 9, 11, 13, \dots$ in order (offset 0), so for $n = 17$ the term is $71717117$. Write
$$N_j(n) = \underbrace{\mathrm{rev}(n)\cdots\mathrm{rev}(n)}_{j \ge 1\ \text{copies}}\,n .$$
The first comment, unsigned, reads

> Conjecture: a(n) is 0 iff n is a palindromic prime == 1,3,7 or 9 (mod 10) and/or n ==0 (mod 3).

The page (read Nov 26) has 17 terms, up to $n = 41$, and no comment on whether the conjecture holds. On the sister entry A110409, Joshua Zucker (May 2006) wrote that the terms for 103, 107, 113, 119, 133, 143, 157, 169, 187, 203, 209 look like zeros but "are not proved (but if there is a term there, it is more than 500)." Nothing since settles them, and searches found nothing else.

(Taken literally, the wording already fails at $n = 77$: it's a palindrome but not prime, and $N_j(77) = 77\cdots77$ is always divisible by 77. That's surely a slip for "palindrome". The counterexample below is a non-palindrome, so it breaks either reading.)

## Counterexample

$n = 119$: not a palindrome, $3 \nmid 119$, last digit 9, and every $N_j(119) = 911\,911\cdots911\,119$ is composite. So $a(119) = 0$ (the term at index 47).

### Proof

For $d$-digit $n$ with $r = \mathrm{rev}(n)$ and $x = 10^d$,
$$N_j = r\,x\,(1 + x + \cdots + x^{j-1}) + n .$$
Here $d = 3$, $x = 1000 \equiv -1 \pmod{7, 11, 13}$ (as $1001 = 7\cdot11\cdot13$), so $1 + x + \cdots + x^{j-1}$ is $\equiv 1$ for odd $j$ and $\equiv 0$ for even $j$, mod each of 7, 11, 13.
- **Even $j$:** $N_j \equiv n \pmod 7$, and $7 \mid 119$, so $7 \mid N_j$.
- **Odd $j$:** $N_j \equiv n - r \pmod{11}$. For an odd number of digits, $n \equiv \mathrm{rev}(n) \pmod{11}$ (same alternating digit sum). Here $119 - 911 = -792 = -11\cdot 72$. So $11 \mid N_j$.

$N_j > 11$ always, so each $N_j$ is composite. For example, $N_1 = 911119 = 11\cdot113\cdot733$.

## More counterexamples

The same argument works for every $n$ with an odd number $d$ of digits that shares a prime factor $q$ with $10^d + 1$. For $d = 3$ that means divisible by 7, 11 or 13. Then 11 handles odd $j$ and $q$ handles even $j$. Below 1000 there are 61 such $n$ that the conjecture says should be nonzero: 119, 133, 143, 169, 187, 203, 209, 217, 221, 247, 253, 259, … This proves seven of Zucker's eleven suspected zeros (119, 133, 143, 169, 187, 203, 209). The other four (103, 107, 113, 157) are primes, and no covering turned up for them. One of them is not a zero: $N_{1368}(107)$, with 4107 digits, is a probable prime (PARI/GP `ispseudoprime` with 20 rounds), and no smaller $j$ gives one.

## Is 119 the smallest?

Every non-palindromic two-digit $n$ not divisible by 3 has a prime with at most 412 copies (`small.py`; the largest is $n = 53$ at 412). 109 has a prime too. 107 has a probable prime at 1368 copies. That leaves 103 and 113, which are unresolved: there's no probable prime up to 1500 copies (`one.py`, Nov 26), and no covering found (`cov1.py`). So 119 is the smallest $n$ proved to be a counterexample, and could be the smallest outright.

## Checks

- `verify.gp` (PARI/GP): checks the formula against the decimal digits and the page's terms for $n = 17, 31$. Then it checks $11 \mid N_j$ (odd $j$) and $7 \mid N_j$ (even $j$) for $j \le 3000$, and the general argument for all 61 values of $n$ below 1000 for $j \le 400$.
- `verify2.py` (Python + gmpy2, separate code): builds $N_j(119)$ as a decimal string and tests the divisor for $j \le 3000$. It also finds no probable prime for $j \le 300$.
- Search scripts: `cov.py` (covering search over all $n$ with $d$ digits), `cov1.py` (one $n$), `small.py` (least prime for each $n < 119$).
- Not checked in Lean.

Run from this folder: `gp -q verify.gp` and `python3 verify2.py 3000`.
