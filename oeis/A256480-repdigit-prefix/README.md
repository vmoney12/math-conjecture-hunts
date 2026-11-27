# A256480: Wu's conjecture is false

**Status as of Nov 26, 2026 (01:00 UTC):** the entry (read Nov 26, page last changed Nov 25 2026) still says "Conjecture: all other terms are nonzero. Conjecture verified for n <= 10^7." The same claim is Conjecture 3 in Wu's arXiv:1503.08883 (v2, Oct 2015). That paper gives no covering for any $n$ coprime to 10, and a web search found no later refutation. Arxiv 2505.00778 (Sierpiński and Riesel repdigits) is about $k\cdot 2^n\pm1$ and doesn't touch this. The nearby results are about digits on the other side or both sides: Grantham, Jarnicki, Rickert and Wagon (Amer. Math. Monthly 2014, arXiv:1903.05023) append repeated digits on the right of $n$ (that refutes Wu's companion conjecture on A256481, which I did not report), Kaper and Stuffelbeam (J. Integer Seq. 2017) alternate left and right, and Wu's paper handles the two-sided sandwich (A090287). None covers a repdigit on the left alone.

## The claim

$a(n)$ is the smallest prime obtained by writing a nonzero repdigit $dd\ldots d$ in front of the decimal digits of $n$, or 0 if there is none. With $k$ the number of digits of $n$ and $R_m = (10^m-1)/9$ these numbers are

$$N(d,m) = d\,R_m\,10^k + n,\qquad 1\le d\le 9,\ m\ge 1.$$

Clearly $a(n)=0$ when $n$ is even or $5\mid n$. The conjecture: $a(n) > 0$ for every other $n$.

## Counterexample

The 101-digit number in `n.txt` (it ends in 3, so it is odd and not divisible by 5):

```
11371821359476844952436818339863365543826172015111505467945682611657354254276218837364653188673901133
```

has $a(n) = 0$: every $N(d,m)$ is composite. (The first example found, 428 digits, is in `first-example-428-digits/` with its own covering of 3 and 49 primes; the same proof and both checks apply to it.)

## Proof (a covering set with period 720)

The moduli are $q = 3$ and the 30 primes in `moduli.txt` (all below $6\cdot 10^6$) (listed with $\mathrm{ord}_{10}(p)$ and $n \bmod p$ in `cover.txt`). Every one of those primes is coprime to $90$ and satisfies $10^{720}\equiv 1 \pmod p$.

1. Since $9$ is invertible mod $p$, $R_m \bmod p$ depends only on $m \bmod \mathrm{ord}_{10}(p)$, which divides 720. So $N(d,m) \bmod p$ depends only on $m \bmod 720$.
2. Mod 3: $R_m\equiv m$ and $3\mid n$, so $N(d,m)\equiv dm \pmod 3$, which has period $3 \mid 720$.
3. For every $d \in \{1,\ldots,9\}$ and every $m \in \{1,\ldots,720\}$, at least one modulus $q$ divides $N(d,m)$ (checked; see below). By 1 and 2 the same holds for every $m\ge1$.
4. $N(d,m) > 10^{k} > q$ for every modulus (the largest is 5882353), so $q$ is a proper divisor and $N(d,m)$ is composite.

Which modulus does the work: $3$ handles $d\in\{3,6,9\}$ for all $m$, and $3\mid m$ for the other digits. $11 \mid n$ handles every even $m$. The rest come from $p\mid N(d,m) \iff 10^m \equiv 1 - v_p/d \pmod p$ with $v_p = 9n\cdot 10^{-k} \bmod p$, so each choice of $n \bmod p$ removes at most one class of $m \bmod \mathrm{ord}_{10}(p)$ per digit.

There are infinitely many such $n$: for every $k \ge 101$ the Chinese remainder theorem gives a $k$-digit $n$ with the residues $n \equiv v_p\,10^k\,9^{-1} \pmod p$, $n \equiv 3 \pmod{30}$, and the same proof applies. (Adding multiples of $30\prod p$ while staying at 101 digits also works.)

## How it was found and checked

- `fac.gp` factors $\Phi_j(10)$ for every $j \mid 5040$ (output in `cyclotomic_factors_5040.txt`).
- `cover.py` writes the covering problem for period $L$ as SAT (one residue per prime, every cell $(d, m \bmod L)$ covered) and solves it with CaDiCaL through PySAT. $L = 720$ was satisfiable in 53 s (`sat_solution_L720.txt`). $L = 72$ found nothing in 10 minutes.
- `cover_min.py` shrinks it: it allows only primes up to $10^7$, solves, then drops the largest prime that isn't needed and solves again until every prime is needed (`sat_solution_L720_minimised.txt`, 30 primes, about 105 s).
- `build_n.py` builds $n$ by CRT.
- Check 1, `verify.gp` (PARI/GP): confirms the periodicity facts and that every $N(d,m)$ for $1\le d\le 9$, $1 \le m \le 720$ has a divisor in the list smaller than itself. Result: 0 uncovered of 6,480, for both examples.
- Check 2, `verify2.py` (Python + gmpy2): builds each number as a decimal string (the digit $d$ written $m$ times, then the digits of $n$), the way the entry's own program does, and tests it against the moduli for every $m \le 1500$. Result: 0 uncovered.
- Not checked in Lean.

Run from this folder: `gp -q verify.gp` and `python3 verify2.py 1500`.
