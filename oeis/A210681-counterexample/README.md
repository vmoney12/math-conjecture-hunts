# A210681 (Zhi-Wei Sun, 2013): 450 is not a sum of four "sandwich" primes

Status: Nov 27, 2026, 01:36 UTC. The OEIS page was read twice tonight (about 01:30 and 01:35 UTC); the second read found no mention of 450 and no exception for this claim. Sun's arXiv paper 1211.1588v29 (read in part) and Pomerance-Weingartner, arXiv 2007.11062, do not contain this claim or the number 450. A web search for 450 with this sequence found nothing related. Nothing posted, nothing sent to the OEIS.

## The claim

Let $S = \{p \text{ prime} : p-1 \text{ and } p+1 \text{ both practical}\}$. In the COMMENTS of A210681, item (1) of "Zhi-Wei Sun also made the following conjectures" reads, as the page has it:

"Any even number greater than 10 can be written as the sum of four elements in the set S = {prime p: p-1 and p+1 are both practical}."

No range or exception is attached. (The sequence's own conjecture, a(n) > 0 for n > 4, is a different statement and is not touched here.)

## The counterexample

$$450 \ne p_1 + p_2 + p_3 + p_4 \quad \text{for all } p_i \in S,$$

repetition allowed. It is the only even $m$ with $10 < m \le 10^7$ that fails.

A hand proof. The elements of $S$ below 450 are

3, 5, 7, 17, 19, 29, 31, 41, 79, 89, 127, 197, 199, 271, 307, 379, 449.

Every $p \in S$ other than 3 is $\equiv 5$ or $7 \pmod{12}$: practical numbers above 2 are divisible by 4 or by 6, so if $p \equiv 1 \pmod 4$ then $p+1 \equiv 2 \pmod 4$ forces $6 \mid p+1$, giving $p \equiv 5 \pmod{12}$; if $p \equiv 3 \pmod 4$ then $6 \mid p-1$, giving $p \equiv 7 \pmod{12}$.

Since $450 \equiv 6 \pmod{12}$, count the copies of 3 used:

- none: four terms from the classes 5 and 7 sum to $8, 10, 0, 2$ or $4 \pmod{12}$, never 6;
- one: the other three must all be $\equiv 5 \pmod{12}$ and sum to 447. Those elements are 5, 17, 29, 41, 89, 197. Without 197 the sum is at most 267; with 197 the other two would sum to 250, and no two of them do;
- two: the other two are one $\equiv 5$ and one $\equiv 7 \pmod{12}$, summing to 444. The partners of 5, 17, 29, 41, 89, 197 would be 439, 427, 415, 403, 355, 247, none of them in $S$;
- three or four: the sum is $\equiv 2$ or $4 \pmod{12}$, or equals 12.

So 450 has no representation.

## How it was checked

1. `t.c` (C, OpenMP): segmented odd sieve, Stewart-Sierpinski practical bitmap by depth-first search, sum-of-three bitmap of $S$, then a word-level block test. Run `./t 10000000` (`r1e7.out`): among even $m$ with $10 < m \le 10^7$, only 450 fails. It also reproduces the page's first 40 terms of A210681.
2. `v450.py` (Python): practical numbers by the definition (subset sums of divisors), primes by trial division, all multisets of four elements of $S$ (`v450.out`): 450 is the only failure in [12, 3000], and neither 447 (three elements) nor 444 (two elements) is representable.
3. `c.gp` (PARI/GP): practical by the Stewart criterion on `factor`, primes by `isprime`, pair-sum table (`c.out`): 450 is the only failure in [12, 10000].

The three methods share no code. The other claims on the page (the main conjecture and items (1b), (2) to (5)) all held to $10^7$; a run to $10^{10}$ is in progress.
