# A308656, Conjecture 2 (Zhi-Wei Sun, 2019): counterexample

Status: Nov 26, 2026 (19:10 UTC). The page was re-read fresh at about 19:10 UTC. It still lists Conjecture 2 as open, verified for n = 1..10^6, and mentions no counterexample to Conjectures 2, 3 or 4. (Conjecture 1 was already refuted on the page in July 2022: Jiao-Min Lin found a(2109982225) = 0.)

## The claim

Conjecture 2: if f(x) is one of x(4x+1), x(5x+2), x(5x+4), x(7x+3)/2, x(7x+5)/2, then every positive integer n can be written as

$$n = (2^a 9^b)^2 + f(c) + \frac{d(3d+1)}{2},\qquad a, b \ge 0,\ c, d \in \mathbb{Z}.$$

## The counterexample

For f(x) = x(4x+1), the number

$$n = 235{,}644{,}514$$

has no such representation. There are 40 values $(2^a 9^b)^2 \le n$; for none of them is $n - (2^a 9^b)^2$ of the form $c(4c+1) + d(3d+1)/2$.

Equivalently, with $u = 8c + 1$ and $v = 6d + 1$, the condition is $48(n - P) + 5 = 3u^2 + 2v^2$; c.gp prints the factorisation of $48(n-P)+5$ for all 40 powers P.

The neighbours are far from the edge: n − 1 = 235,644,513 has 67 representations and n + 1 = 235,644,515 has 25.

It is the only miss for this f below 10^9. A second one turned up in the 10^10 run: n = 9,974,943,843 also has no representation (neighbours 59 and 100; the same three programs agree, c2.gp for PARI). These two are the only misses for this f below 10^10. The other four f in Conjecture 2, and the seven forms in Conjectures 3 and 4, have no miss below 10^9.

## How it was checked

Three independent programs agree:

1. p.c (C, OpenMP): a bitset of all values f(c) + g(d) up to N, then each n is tested against every power. It reproduces the page's first 30 terms of a(n) for the Conjecture 1 form, and re-finds Lin's counterexample a(2109982225) = 0 as the only miss of that form below 2.2·10^9.
2. v.py (plain Python, exact integers): loops over every power and every c, and tests whether 24r + 1 is a perfect square for the remainder r. Gives 67, 0, 25 for n − 1, n, n + 1, and matches the C program's first terms for this f (1, 1, 1, 2, 2, 4, 2, 3, 4, 1).
3. c.gp (PARI/GP): the same count written separately. Gives [67, 0, 25].

Files: p.c, runall.sh (all 12 forms), v.py, c.gp, all1e9.out (the 10^9 run of all 12 forms).

Nothing has been posted outside this project, and the OEIS entry has not been edited.
