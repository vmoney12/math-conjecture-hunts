# A308644 (Zhi-Wei Sun, 2019): counterexamples to two of its conjectures

Status: Nov 26, 2026 (19:24 UTC). The page was re-read fresh at about 19:22 UTC. It still states both conjectures as open, verified for n = 1..10^6, and has no comment reporting a counterexample.

## The claims

The sequence counts representations $n = (3^a 5^b)^2 + \frac{c(3c+1)}{2} + \frac{d(7d+1)}{2}$ with $a, b \ge 0$ and $c, d \in \mathbb{Z}$.

- Conjecture 1: a(n) > 0 for all n > 0, and also every positive integer is $(3^a 5^b)^2 + \frac{c(3c+1)}{2} + \frac{d(7d+3)}{2}$ with $a, b \ge 0$, $c, d \in \mathbb{Z}$.
- Conjecture 2: for r = 1 and for r = 3, every positive integer is $(3^a 4^b)^2 + \frac{c(3c+1)}{2} + \frac{d(7d+r)}{2}$ with $a, b \ge 0$, $c, d \in \mathbb{Z}$.

## The counterexamples

1. Conjecture 1, second sentence (the $d(7d+3)/2$ form with $(3^a 5^b)^2$): $n = 108{,}011{,}768$ and $n = 442{,}043{,}442$ have no representation. These are the only misses below $10^9$. Neighbours: 70 and 38 representations for 108,011,767 and 108,011,769; 32 and 40 for 442,043,441 and 442,043,443.
2. Conjecture 2 with r = 3: $n = 7{,}654{,}105$ has no representation, the only miss below $10^9$. Neighbours: 23 and 54.

The main statement a(n) > 0 (the $d(7d+1)/2$ form) and Conjecture 2 with r = 1 have no miss below $10^9$.

## How it was checked

Three independent programs agree on every count above:

1. p2.c (C, OpenMP): a bitset of all values f(c) + g(d) up to N, then each n is tested against every power. Run by runall2.sh (forms tagged A308644c1, c1b, c2r1, c2r3); output in all2_1e9.out. It reproduces the first 30 terms of A308644.
2. v.py (plain Python, exact integers): loops over every power and every d, and tests whether 24r + 1 is a perfect square for the pentagonal remainder r. Usage: `python3 v.py 3 5 3 108011768 442043442` and `python3 v.py 3 4 3 7654105`.
3. c.gp (PARI/GP): loops over c instead, and tests the $d(7d+r)/2$ part by whether $56m + r^2$ is a square with root $\equiv \pm r \pmod{14}$. It also reproduces the page's first 30 terms exactly.

Nothing has been posted outside this project, and the OEIS entry has not been edited.
