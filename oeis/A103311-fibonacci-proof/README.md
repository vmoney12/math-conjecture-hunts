# A103311: the Fibonacci conjecture is true (proof)

**Status as of Nov 26, 2026 (06:59 UTC):** A103311 (Paul Barry, 2005), "A transform of the Fibonacci numbers", has
$$\sum_{n\ge0} a(n)x^n = \frac{x(1-x)^2}{1-3x+4x^2-2x^3+x^4},\qquad a(n) = 3a(n-1)-4a(n-2)+2a(n-3)-a(n-4).$$
Its comment reads "Conjecture: all elements in absolute value are Fibonacci numbers." The page (re-read fresh Nov 26) says nothing about a proof. This is a proof, not a counterexample.

## Claim

For $n \ge 4$ write $n = 5k + 4 + j$ with $k \ge 0$ and $0 \le j \le 4$. Then
$$a(n) = (-1)^{k+1}\,\big[F_{5k+3},\ F_{5k+5},\ F_{5k+6},\ F_{5k+6},\ 0\big]_j ,$$
and $a(0..3) = 0, 1, 1, 0$. So $|a(n)|$ is always a Fibonacci number (with $0 = F_0$).

## Proof

Call the right-hand side $u(n)$ (with $u(0..3) = 0,1,1,0$).

1. **$u$ satisfies an order-10 recurrence.** From $F_{m+2r} = L_r F_{m+r} - (-1)^r F_m$ with $r = 5$, $L_5 = 11$: $F_{m+10} = 11F_{m+5} + F_m$. With the sign $(-1)^{k+1}$ flipping each block, every slot gives $u(n+10) = -11\,u(n+5) + u(n)$ for $n \ge 4$; for $n = 0..3$ it is checked directly. So $u$ has characteristic polynomial $Q(x) = x^{10} + 11x^5 - 1$.
2. **$a$ satisfies the same recurrence.** The characteristic polynomial of $a$ is $P(x) = x^4 - 3x^3 + 4x^2 - 2x + 1$, and
$$x^{10} + 11x^5 - 1 = (x^4 - 3x^3 + 4x^2 - 2x + 1)(x^6 + 3x^5 + 5x^4 + 5x^3 - 2x - 1).$$
So any sequence satisfying $P$'s recurrence satisfies $Q$'s.
3. **Same start.** $a(0..9) = 0, 1, 1, 0, -2, -5, -8, -8, 0, 21$ $= u(0..9)$.

Two sequences with the same order-10 recurrence and the same first 10 terms are equal. $\square$

(Equivalently: the roots of $P$ are $\varphi e^{\pm \pi i/5}$ and $\varphi^{-1} e^{\pm 2\pi i/5}$, four of the ten roots of $Q$, which is where the period-5 Fibonacci blocks come from. The page's own closed form uses the same four.)

## Checks

`p.gp` (PARI/GP): checks $Q \bmod P = 0$ and prints $Q/P$; checks the block formula against the g.f. for $n \le 2000$; computes the terms a second way, from the recurrence, and tests each $|a(n)|$ for being Fibonacci by the $5m^2 \pm 4$ square test, $n \le 2000$; checks $u$ satisfies $Q$'s recurrence. All pass. Run with `gp -q p.gp`. Not checked in Lean.
