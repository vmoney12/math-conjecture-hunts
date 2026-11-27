# A046385: the conjecture that the sequence is finite is false

**Entry.** [A046385](https://oeis.org/A046385): $a(n)$ is the smallest palindrome with exactly $n$ palindromic prime factors (counted with multiplicity) and no other prime factors.

**Conjecture (Hugo Pfoertner, Aug 13 2019, in the entry).** The DATA lists $a(0),\dots,a(13)$. A comment adds $a(15)=405504$, $a(16)=40955904$ and $a(20)=677707776$, notes that any other term has at least 18 digits, and says: "Conjecture: The sequence is finite and has no other terms than those shown here." So no such palindrome should exist with $\Omega(N) = 14, 17, 18, 19$ or $\Omega(N) \ge 21$.

**Status when checked (Nov 25 2026).** The entry, at revision #21 of Jan 24 2021, still states the conjecture. It has no term for $n = 14, 17, 18, 19$, and neither number below appears on it.

## Counterexamples

Each $N$ below is a palindrome, and each of its prime factors is a palindromic prime. This was checked in two independent ways. PARI/GP `factor` and `isprime` give a proven factorization. SymPy multiplied out the factorization exactly and checked each factor with `isprime` (`verify_all.gp`).

| $n$ | palindrome $N$ | factorization | digits | smallest? |
|---|---|---|---|---|
| 14 | $2703804314134083072$ | $2^{9}\cdot 3\cdot 11^{2}\cdot 1884881\cdot 7718177$ | 19 | **yes** |
| 14 | $29336368511586363392$ | $2^{11}\cdot 11\cdot 353\cdot 3689003009863$ | 20 | no |
| 17 | $4095594495590809559080955944955904$ | $2^{12}\cdot 3^{2}\cdot 11\cdot 101\cdot 100000100000010000001000001$ | 34 | not known |
| 18 | $4648913231323198464$ | $2^{10}\cdot 3^{4}\cdot 11\cdot 757\cdot 919\cdot 7324237$ | 19 | **yes** |
| 19 | $6718359728573362633758279538176$ | $2^{9}\cdot 3^{5}\cdot 7^{2}\cdot 11\cdot 101\cdot 991920533313335029199$ | 31 | not known |

That gives

$$a(14) = 2703804314134083072, \qquad a(18) = 4648913231323198464,$$

$$10^{20} < a(17) \le 4095594495590809559080955944955904, \qquad 10^{20} < a(19) \le 6718359728573362633758279538176.$$

The exhaustive search below $10^{20}$ finds nothing for $n = 17$, $19$ or $21$. Both new exact terms have 19 digits, which fits the entry's remark that any further term has at least 18 digits. The $n=17$ example is $a(16)\cdot 100000100000010000001000001$, where the second factor is a palindromic prime.

## Why the earlier search missed them

The search behind the conjecture factored every palindrome up to 11 digits. The new terms are 19 digits or more. Most also have one or two large palindromic prime factors (7 to 21 digits), so a search built from products of small palindromic primes would miss them as well.

## Method

Let $S$ be the 113 palindromic primes below $10^6$. No palindromic prime has 6 digits, and the next after $S$ is $1003001$. Write $N = m\cdot C$, where $m$ is the $S$-part of $N$ and $C$ is a product of $r$ palindromic primes that are each at least $1003001$. Since $N$ cannot end in 0, $m$ never contains both 2 and 5.

* **Directed search for $r=1$ (`pdfs.c`).** For each $m$ with $\Omega(m)=n-1$ and each odd length $\ell$, it looks for palindromic primes $x$ of length $\ell$ that make $mx$ a palindrome. Even-length palindromes of more than two digits are multiples of 11, so they are never prime. The digits of $x$ are chosen from the outside in. With $k$ outer digits of $x$ fixed:
  * the low $k$ digits of $mx$ are known exactly;
  * the top $k$ digits of $mx$ lie in an interval of width about $m/10^{D-\ell}$;
  * the two must be mirror images, which prunes by about a factor of 10 per digit.

  An even total length $D$ needs $11 \mid m$. This search reaches 38-digit $N$.
* **Exhaustive search below a bound $B$ (`exh.c`).**
  * $r=0$: list every $S$-smooth $N\le B$ with $\Omega(N)=n$.
  * $r=1$: run the directed search over every $m \le B/1003001$ with $\Omega(m) = n-1$.
  * $r=2$: try every pair of large palindromic primes $p\le q$ with $mpq\le B$, for every $m$ with $\Omega(m) = n-2$.
  * $r\ge 3$ cannot occur. It would need $2^{n-3} \le m \le B/1003001^3$, and that fails for $B=2.7\cdot 10^{18}$ with $n=14$ and for $B = 10^{20}$ with $n\ge 17$.

  It was run with $B$ set to the first hit, for $n=14$ and for $n=18$. For $n=14$ it turned up the smaller term $2703804314134083072$, an $r=2$ case. It was also run with $B=10^{20}$ for $n=17,19,21$, and found nothing.
* **Checks of the code.**
  * `exh` reproduces every known term: $a(1),\dots,a(13)$, $a(15)$, $a(16)$ and $a(20)$.
  * `brute.gp` (driven by `full.gp`) is an independent check. It factors every palindrome up to $10^{12}$, about $2\cdot 10^6$ of them, with PARI's `factor`, and keeps those whose prime factors are all palindromes. Its list agrees exactly with `exh`: the same 56,526 palindromes with the same $\Omega$. (The brute force also lists $N=1$.)
  * The $r=2$ case starts only above $10^{12}$, so the comparison was repeated up to $10^{14}$. It again agrees exactly: 443,818 palindromes, 19 of them $r=2$ cases.

## Heuristic: probably infinite

Fix $m$. There are about $10^{(\ell-1)/2}\cdot\frac{10}{\ell\ln 10}$ palindromic primes with $\ell$ digits, and a $D$-digit number is a palindrome with probability about $10^{-\lfloor D/2\rfloor}$. That gives about $\frac{c}{\ell\sqrt m}$ palindromes of the form $N = mx$ per odd length $\ell$. Summed over $\ell$, this diverges like $\log \ell$. So for each fixed $n$ we should expect infinitely many such palindromes, and so a term for every $n$, even though they become rare quickly. The counterexamples above fit that picture.

## Files

* `pdfs.c`: the directed $r=1$ search.
* `exh.c`: the exhaustive search below a bound.
* `palprimes.txt`: the 113 palindromic primes below $10^6$.
* `verify_all.gp`: the PARI check of every counterexample. `verify.gp`, `verify2.gp` and `v3.gp` are earlier checks.
* `brute.gp` and `full.gp`: the brute-force cross-check.

Not checked in Lean. The checks are exact integer arithmetic in two separate systems.
