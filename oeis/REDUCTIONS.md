# OEIS conjectures reduced to other problems

Written Nov 26, 2026 (04:25 UTC; sections added 05:25 and 06:00 UTC). None of these is a counterexample. Three show the conjecture is exactly a known open problem (Lehmer, almost perfect numbers, order-3 Wieferich primes), so a search can't settle it. The other two shrink the conjecture to a much smaller check. All five are in Epoch AI's "OEIS Open" benchmark.

## A051903 (Ordowski 2019) is equivalent to Lehmer's totient problem

$a(n)$ is the largest exponent in the factorization of $n$. The conjecture: no composite $n > 4$ has $n \equiv a(n) \pmod{\varphi(n)}$.

**Claim.** A composite $n > 4$ with $\varphi(n) \mid n - a(n)$ must be squarefree, so it is a composite $n$ with $\varphi(n) \mid n - 1$, i.e. a Lehmer number. Hence the conjecture is exactly Lehmer's conjecture (1932), still open; any Lehmer number has at least 15 prime factors and exceeds $10^{30}$ (Cohen and Hagis 1980).

**Proof.** Write $n = \prod p^{a_p}$ and $e = a(n) \ge 2$. For each $p$ with $a_p \ge 2$, $p^{a_p-1} \mid \varphi(n) \mid n - e$ and $p^{a_p - 1} \mid n$, so $p^{a_p-1} \mid e$. For the prime $q$ with $a_q = e$ this gives $q^{e-1} \le e$, which forces $q = 2$, $e = 2$; then every $p$ with $p^2 \mid n$ divides 2. So $n = 4m$ with $m$ odd and squarefree, and $2\varphi(m) \mid 4m - 2$, i.e. $\varphi(m) \mid 2m - 1$. For $m > 1$, $\varphi(m)$ is even and $2m - 1$ is odd, a contradiction; $m = 1$ gives $n = 4$. $\square$

## A215926 (Marcus 2012) is equivalent to "every almost perfect number is a power of 2"

$a(n)$ is the least deficient $k$ with $kn$ perfect or abundant. The conjecture: $a(n)$ is always 1, 3 or a power of 2. Write $h(m) = \sigma(m)/m$, so $h(ab) \le h(a)h(b)$, with equality when $\gcd(a,b) = 1$. A number $k$ is almost perfect if $\sigma(k) = 2k - 1$; whether any exist besides powers of 2 is a classical open problem (such a $k$ would be an odd square).

**Claim.** The conjecture holds if and only if every almost perfect number is a power of 2.

**Proof.** Let $n$ be deficient (otherwise $a(n) = 1$).

- *$n$ even:* $3 \nmid n$ (multiples of 6 are not deficient), and $h(3n) = \tfrac43 h(n) \ge \tfrac43\cdot\tfrac32 = 2$, so $a(n) \in \{2, 3\}$.
- *$n$ odd:* $h(2^j n) = (2 - 2^{-j})h(n) \to 2h(n) > 2$, so some power of 2 works. If $a(n) = k$ is not a power of 2, take $2^j < k < 2^{j+1}$. Then $2^j$ fails, so $(2 - 2^{-j})h(n) < 2 \le h(kn) \le h(k)h(n)$, giving $h(k) > 2 - 2^{-j}$, i.e. $2k - \sigma(k) < k/2^j < 2$. As $k$ is deficient, $\sigma(k) = 2k - 1$: $k$ is almost perfect.

Conversely, let $k$ be the least almost perfect number that is not a power of 2, with $2^j < k < 2^{j+1}$. The interval $I = [\,1 + \tfrac{1}{2k-1},\ 1 + \tfrac{1}{2^{j+1}-1})$ is nonempty, and abundancies of odd numbers coprime to $k$ are dense in $[1, \infty)$ (products of large primes), so pick such an $n$ with $h(n) \in I$. Then $n$ is deficient, $h(kn) = (2 - \tfrac1k)h(n) \ge 2$, and any deficient $k' < k$ with $h(k'n) \ge 2$ would need $h(k') \ge 2/h(n) > 2 - 2^{-j}$, so $2k' - \sigma(k') < k'/2^j < 2$, making $k'$ almost perfect: a power of 2 that large exceeds $k$, and any other contradicts the choice of $k$. So $a(n) = k$, which is not 1, 3 or a power of 2. $\square$


## A268597 (unsigned) follows from a Goldbach-type statement

$a(n)$ is the least $x$ with $(x - 1) \bmod \varphi(x) = n$. The conjecture: $a(n) > 0$ for all $n$, i.e. every $n$ occurs as such a residue.

**Claim.** If every even number $E \ge 16$ is $p + q$ with primes $5 \le p < q$ (call this (G)), then the conjecture holds. Without (G), it holds for every $n \le 10^{10}$.

**Witnesses.** In each case $x - 1 - n$ is a multiple of $\varphi(x)$ and $n < \varphi(x)$.
- $n = 0$: $x = 1$.
- $n + 1 = 2^b$, $b \ge 1$: $x = 2^{b+1}$, $\varphi = 2^b$, residue $2^b - 1$.
- $n + 1 = 2^b p^j$, $b \ge 1$, $p$ an odd prime: $x = 2^b p^{j+1}$. Then $x - 1 - n = 2^b p^j (p - 1) = 2\varphi(x)$, and $n < \varphi(x) = 2^{b-1}p^j(p-1)$ as $p \ge 3$.
- $n$ even, $n + 1 = p$ prime: $x = p^2$, $x - 1 = p(p-1) + (p - 1)$.
- $n$ even otherwise: $n + 2 = p + q$ with odd primes $p < q$ gives $x = pq$: $x - 1 = \varphi(x) + (p + q - 2)$, and $p + q - 2 < (p-1)(q-1)$ iff $(p-2)(q-2) > 1$.
- $n$ odd, $n + 1 = 2^b m$ with $m > 1$ odd and not a prime power (so $m \ge 15$): $m + 1 = p + q$ with $5 \le p < q$ gives $x = 2^b pq$. Then $x - 1 - n = 2^b(pq - p - q + 1) = 2\varphi(x)$, and $n < \varphi(x) = 2^{b-1}(p-1)(q-1)$ because $(p-3)(q-3) \ge 6$.

The even case needs $n + 2 \ge 16$ to be a sum of two distinct odd primes, which (G) gives, and the odd case is (G) for $E = m + 1$. Small $n$ are covered directly. $\square$

**Checks.** `g.c` finds a witness of these kinds for every $n \le 10^{10}$; the largest smallest $p$ needed is 1877. `check.py` confirms each formula against brute force for small $n$. Goldbach is verified to $4\cdot 10^{18}$, but that record doesn't give (G) directly, because it asks for $p \ge 5$ and $p \ne q$.

## A007406 (Eldar and Ordowski 2019): the composite case needs a prime $q$ with $q^3 \mid H^{(2)}_M$

$a(n)$ is the numerator of $H^{(2)}_n = \sum_{k \le n} 1/k^2$. The conjecture: $\gcd(n, a(n-1)) = 1$ for composite $n > 3$. (For prime $n > 3$ the gcd is $n$, by Wolstenholme.) The page checked $n \le 10^5$.

**Reduction.** Neither 2 nor 3 divides any $a(m)$. For a prime $q \ge 5$, split $H^{(2)}_N$ into the terms with $q \nmid k$ and the rest:
$$H^{(2)}_N = U_N + q^{-2} H^{(2)}_{\lfloor N/q \rfloor},\qquad U_N = \sum_{k \le N,\ q \nmid k} k^{-2}.$$
A full block of $q - 1$ consecutive units sums to $0 \bmod q$. So for $n = q(M+1)$, $q \mid a(n-1)$ iff $v_q(H^{(2)}_M) \ge 3$. Any $M$ with $v_q(H^{(2)}_M) \ge 2$ has a parent $\lfloor M/q \rfloor$ with the same property, so every such $M$ sits in a tree above a root $M_0 < q$ with $q^2 \mid H^{(2)}_{M_0}$.

**Search.** `w.c` scans every prime $5 \le q < 2{,}642{,}245$ and every $M_0 < q$, working mod $q^3$. Roots exist only for $q = 7$ ($M_0 = 3$, where $H^{(2)}_3 = 49/36$), $q = 16843$ and $q = 2124679$ ($M_0 = (q-1)/2$ and $q - 1$: these are the two known Wolstenholme primes). None has $v_q \ge 3$. `kids.py` checks all $q$ children of each root: none has $v_q \ge 2$, so each tree ends there. Hence no prime below $2{,}642{,}245$ divides $a(n-1)$ for any composite multiple $n$ of it. In particular the conjecture holds for every composite $n$ whose prime factors are all below $2{,}642{,}245$, including every composite $n < 5{,}284{,}490$.

**Heuristic.** A prime $q$ has about $1/q$ roots, and each root has about a $1/q^2$ chance of leading to a counterexample. The expected number of counterexamples beyond the search is $\sum_{q > 2.6\cdot 10^6} q^{-3}$, which is negligible.

**Checks.** `v.py` (exact fractions, separate code) checks the conjecture for $n \le 3000$, that 2 and 3 never divide a numerator, the reduction for $q < 60$, and the roots for $q < 300$ against `w.c`.

## A002326 (Ordowski 2014) is equivalent to "no prime $p$ has $p^3 \mid 2^{p-1} - 1$"

$a(n)$ is the multiplicative order of 2 mod $2n + 1$. The conjecture: $a((p^3-1)/2) = p\,a((p^2-1)/2)$ for every odd prime $p$, i.e. $\operatorname{ord}_{p^3}(2) = p \cdot \operatorname{ord}_{p^2}(2)$. (Section added 06:00 UTC.)

**Claim.** The conjecture fails at $p$ exactly when $p^3 \mid 2^{p-1} - 1$, a Wieferich prime of the next order. No such prime is known. The only Wieferich primes known are 1093 and 3511, and for both $v_p(2^{p-1} - 1) = 2$. Dorais and Klyve (J. Integer Sequences 14, 2011) found no other Wieferich prime below $6.7 \cdot 10^{15}$, so any counterexample is beyond that.

**Proof.** Let $d = \operatorname{ord}_p(2)$ and $v = v_p(2^d - 1) \ge 1$. Any $k$ with $2^k \equiv 1 \pmod{p^j}$ is a multiple of $d$, and lifting the exponent gives $v_p(2^{dm} - 1) = v + v_p(m)$. So $\operatorname{ord}_{p^j}(2) = d\,p^{\max(0,\, j - v)}$, and
$$\frac{\operatorname{ord}_{p^3}(2)}{\operatorname{ord}_{p^2}(2)} = p^{\max(0,3-v) - \max(0,2-v)} = \begin{cases} p & v \le 2,\\ 1 & v \ge 3.\end{cases}$$
Finally $v_p(2^{p-1} - 1) = v + v_p\big(\tfrac{p-1}{d}\big) = v$. $\square$

**Checks.** `scripts-held/a002326-r.gp` checks the conjecture directly for $p < 20000$, the order formula for $p < 3000$ and $j \le 4$, and that the only Wieferich primes below $10^7$ are 1093 and 3511, both with valuation 2.
