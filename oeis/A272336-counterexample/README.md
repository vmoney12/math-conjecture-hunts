# A272336 (Zhi-Wei Sun, Apr 2016): the pair (1,60) fails at 39063

Status: Nov 27, 2026, 02:25 UTC. The OEIS page was read twice tonight (about 02:05 and 02:11 UTC). Both reads returned the COMMENTS, examples, references and the Mathematica program, but not the NAME or DATA lines; neither read found 39063 anywhere, and no exception, verification range or later correction is attached to part (ii). The only later edit noted is "Typo in example fixed by Zak Seidov, Apr 26 2016". Sun's paper (arXiv 1604.06723, J. Number Theory 175 (2017), 167-190) was also read; its Conjecture 4.10(iv) contains the same pair with no remark. The b-file was not opened. Nothing posted, nothing sent to the OEIS.

## The claim

Part (ii) of the conjecture on the page, as the page has it (short pieces): for each ordered pair (a,b) = (1,1), (1,15), (1,20), (1,36), (1,60), (9,260), any positive integer can be written as x^2 + y^2 + z^2 + w^2 "with x,y,z,w nonnegative integers and w > 0 (or z > 0)" "such that a*x^4 + b*y^3*z is a square."

Sun's paper states the stronger Conjecture 4.10(iv): for nonzero integers a, b with gcd(a,b) squarefree, a x^4 + b y^3 z is *suitable* "if and only if (a, b) is among the ordered pairs (1,1), (1,15), (1,20), (1,36), (1,60), (1,1680), (9,260)". Definition 1.1 of the paper: P is suitable "if any n ∈ N can be written as x^2 + y^2 + z^2 + w^2 with x, y, z, w ∈ N such that P(x, y, z, w) is a square."

## The counterexample

$$39063 = 3\cdot 29\cdot 449 \ne x^2+y^2+z^2+w^2 \text{ with } x^4 + 60\,y^3 z \text{ a square}, \qquad x,y,z,w \ge 0.$$

There are 27000 ordered representations of 39063 as a sum of four squares of nonnegative integers ($r_4(n)/16 = 8\sigma(n)/16 = 27000$, all four entries nonzero because $39063 \equiv 7 \pmod 8$), and for none of them is $x^4 + 60y^3z$ a square. So (1,60) fails part (ii) in both the "w > 0" and the "z > 0" versions, and it fails Sun's definition of suitable with no positivity condition at all.

It is the smallest failure. Up to $3\cdot 10^6$ the failures are exactly

$$39063,\ 156252 = 4\cdot 39063,\ 625008 = 4^2\cdot 39063,\ 2500032 = 4^3\cdot 39063.$$

### Infinitely many counterexamples

Every $4^k\cdot 39063$ fails. If $n \equiv 0 \pmod 4$, then in $n = x^2+y^2+z^2+w^2$ either all four entries are even or all four are odd. If $x, y, z$ are all odd, then $x^4 \equiv 1$ and $60y^3z \equiv 4 \pmod 8$, so $x^4 + 60y^3z \equiv 5 \pmod 8$ is not a square. If all are even, write $x = 2x'$ and so on; then $x^4 + 60y^3z = 16(x'^4 + 60y'^3z')$, which is a square exactly when $x'^4 + 60y'^3z'$ is. So a good representation of $4m$ halves to a good representation of $m$, and if $m$ fails, $4m$ fails.

## The other pairs

The other five pairs of part (ii) hold up to $3\cdot 10^6$ in both versions (`r3e7.out`). The paper's extra pair (1,1680) holds up to $2\cdot 10^5$; a run to $3\cdot 10^6$ is in `r2_3e6.out` when finished. Part (i) of the page's conjecture holds up to $3\cdot 10^7$: no zeros, and $a(n) = 1$ exactly for the 14 listed values and $4^k\cdot\{1, 7, 79\}$ (49 values in that range).

## How it was checked

1. `t.c` (C, OpenMP): for each pair, a bitmap of $x^2+y^2+z^2$ over the good triples, then a test of every $w$. Run `./t 30000000 3000000` (`r3e7.out`). It reproduces the examples on the page ($a(n) = 1$ at 1, 7, 23, 31, 71, 79, 191, ..., 9983).
2. `t2.c` (C): the same test written separately, reporting "any", "w > 0" and "z > 0" side by side.
3. `v.py` (Python, exact integers and `math.isqrt`): every representation of 39062, 39063, 39064, 156251, 156252, 156253 counted and tested, and a direct search of all $n \le 50000$ (`v.out`): 39063 has 27000 representations and none good; 156252 has 81000 and none good; 39063 is the only failure up to 50000.
4. `c.gp` (PARI/GP, `issquare`): 39063 gives [27000, 0]; 156252 gives [81000, 0]; for odd $x, y, z$, $x^4+60y^3z \bmod 8$ is always 5 (`c.out`).

The C, Python and PARI programs share no code.
