# A134492: counterexample to the Pythagorean-perimeter conjecture

**Entry:** [A134492](https://oeis.org/A134492), $a(n) = F(6n)$.

**Conjecture (Felix Huber, Nov 03 2023, on the entry):** "For n >= 2, the terms of this sequence are exactly those Fibonacci numbers which are the sum of the three numbers of a Pythagorean triple (checked up to F(80))."

**Status when checked (Nov 25, 2026):** the entry (last modified Oct 20, 2026) has no comment proving or refuting it, and a web search found nothing. The entry's edit history page could not be read (the site blocks automated reads of it), so a pending edit cannot be ruled out.

## Counterexample

$F(45) = 1134903170 = 2 \cdot 5 \cdot 17 \cdot 61 \cdot 109441$, and $45$ is not a multiple of $6$, yet

$$F(45) = a + b + c,\qquad (a,b,c) = 109441\cdot(3145,\ 2928,\ 4297) = (344191945,\ 320443248,\ 470267977),$$

with $3145^2 + 2928^2 = 4297^2$ (Euclid generator $m = 61$, $n = 24$). The primitive triple has perimeter $2m(m+n) = 2\cdot 61\cdot 85 = 10370$, and $10370 \cdot 109441 = F(45)$.

$F(45)$ is not of the form $F(6n)$: $F(42) = 267914296 < F(45) < F(48) = 4807526976$. It is also below $F(80)$, inside the range the comment says was checked.

## Infinitely many counterexamples

Since $F(45) \mid F(45j)$, the number $10370$ divides every $F(45j)$, so $F(45j) = k\cdot 10370$ is the perimeter of $k\cdot(3145, 2928, 4297)$. For odd $j$, $45j$ is odd, hence not a multiple of $6$. So every $F(45j)$ with $j$ odd is a counterexample.

Up to $F(120)$ the Fibonacci numbers that are perimeters but not $F(6n)$ are $F(k)$ for $k = 45, 57, 63, 69, 75, 81, 99, 105, 117$. All $F(6n)$ with $12 \le 6n \le 120$ are perimeters, so that half of the claim holds in this range.

**Primitive reading.** If "Pythagorean triple" meant primitive triples only, the claim would fail too: $F(18) = 2584$ (a listed term) is not a primitive perimeter, and $F(81)$, $F(105)$, $F(117)$ are. So the intended reading must be all triples, which is the one refuted above.

## How it was checked

A perimeter of a Pythagorean triple is exactly $P = 2k\,m\,(m+n)$ with $m > n \ge 1$, $\gcd(m,n) = 1$, $m - n$ odd, $k \ge 1$.

1. `fibperim.gp` (PARI/GP 2.15): for each $k \le 120$, factor $F(k)/2$ and search divisor pairs $m < q < 2m$, $q$ odd, $\gcd(m,q)=1$, $mq \mid F(k)/2$.
2. `verify_fib.py` (plain Python integers, own Miller-Rabin and Pollard rho factoring, different search order): same question, builds the triple, and asserts $a^2+b^2=c^2$ and $a+b+c=F(k)$ for each hit. It reproduces the same nine exceptions and checks the $F(45j)$ family for $j = 1,3,5,7,9,11$. Output in `verify_fib.out`.
3. `gp_check.out`: the explicit identities for $F(45)$ in PARI exact arithmetic.
4. `fibprim.gp`: the primitive-only reading.

No Lean proof: installing a Lean toolchain here needs a download outside the package registries. The certificate is three integer identities that anyone can check by hand or in any CAS.
