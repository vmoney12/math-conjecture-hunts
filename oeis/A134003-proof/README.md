# A134003: Layman's conjecture is true (proof)

**Status as of Nov 26, 2026 (09:05 UTC):** proof, not a counterexample. Held for the morning update.

A134003 lists the positive $n$ with $n^2 + (n+5)^2$ prime. The page (read fresh Nov 26) has an unsigned comment in John W. Layman's entry (Oct 1, 2007):

> Conjecture. If n is in this sequence then n(n+5)=a(a+5)+b(b+5) is not solvable in integers. (This has been verified up to n=500.)

Read literally, "in integers" can't be right, since $b = 0$ always gives a solution. So the claim to prove is: there are no solutions other than the trivial ones where $b(b+5) = 0$ or $a(a+5) = 0$. In particular there are none in positive integers $a, b$.

## Proof

Put $N = 2n + 5$, $A = 2a + 5$, $B = 2b + 5$. Since $4m(m+5) = (2m+5)^2 - 25$, the equation is
$$N^2 + 25 = A^2 + B^2 .$$
Also $n^2 + (n+5)^2 = (N^2 + 25)/2 =: q$, which is prime because $n$ is in the sequence. So $A^2 + B^2 = 2q$.

$N$ is odd, so $N^2 + 25 \equiv 26 \equiv 2 \pmod 8$, which makes $q \equiv 1 \pmod 4$. By Jacobi's two-square formula, the number of integer pairs $(A, B)$ with $A^2 + B^2 = 2q$ is $r_2(2q) = 4\,(d_1(2q) - d_3(2q))$. Here $d_i$ counts divisors that are $\equiv i \pmod 4$. The odd divisors of $2q$ are $1$ and $q$, both $\equiv 1 \pmod 4$, so $r_2(2q) = 8$.

Since $n \ge 1$ gives $N \ge 7 \ne 5$, the eight pairs $(\pm N, \pm 5)$ and $(\pm 5, \pm N)$ are distinct, so they are all the solutions. In every one of them, either $B = \pm 5$, i.e. $b \in \{0, -5\}$ and $b(b+5) = 0$, or $A = \pm 5$ and $a(a+5) = 0$. $\square$

## The converse also holds

If $q$ is composite, there is a nontrivial integer solution. Write $x = (N+5)/2$ and $y = (N-5)/2$, so $q = x^2 + y^2$. Any common divisor of $x$ and $y$ divides $x - y = 5$. So a prime $p \equiv 3 \pmod 4$ can't divide $q$: it would have to divide both $x$ and $y$. Every divisor of $q$ is therefore $\equiv 1 \pmod 4$, and $r_2(2q) = 4\,d(q) \ge 12 > 8$ for composite $q$. That gives a pair $(A, B)$ outside the eight trivial ones. Both entries are odd, because $2q \equiv 2 \pmod 4$. So $a = (A-5)/2$ and $b = (B-5)/2$ are integers, with $a(a+5)$ and $b(b+5)$ both nonzero.

So $n$ is in A134003 exactly when the equation has only trivial integer solutions. For solutions in positive integers, the same holds for every $n \le 3000$: all 2,216 of these $n$ with $q$ composite have one. (A positive solution can fail to exist only if every extra representation has $|A|$ or $|B|$ in $\{1, 3\}$.)

## Checks

`check.py` (sympy, brute force; output `check.out`):

- The page's first 25 terms match.
- The identity $2(n^2 + (n+5)^2) = (2n+5)^2 + 25$ holds.
- For every $n \le 3000$ in the sequence, there is no solution with $1 \le a \le b$.
- For every $n \le 400$ in the sequence, the only integer solutions of $A^2 + B^2 = 2q$ with $A, B$ odd are $(\pm N, \pm 5)$ up to order.

Not checked in Lean.
