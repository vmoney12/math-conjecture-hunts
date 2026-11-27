# A289411: the symmetry conjecture holds for every $k$ (proof)

**Status as of Nov 26, 2026 (05:50 UTC):** A289411 (Rémy Sigrist, Jul 2017) is $a(n) = \sum_{j=0}^{n} \operatorname{sign}(s(5j) - s(j))$, with $s$ the decimal digit sum. The page (read Nov 26) states, for $k = 1, \dots, 6$ and $m_k = 10^k/2 - 1$, that $a(m_k - i) = a(m_k + i)$ for $i = 0, \dots, m_k$, and says the relation "is conjectured to hold for any k > 0". Nothing on the page or in searches proves it.

This is a short proof that it holds for every $k \ge 1$. It's not a counterexample.

## Proof

Fix $k$ and let $N = 10^k - 1$, so $N = 2m_k + 1$. Write $t(j) = \operatorname{sign}(s(5j) - s(j))$.

**Lemma.** For $0 \le j \le N$, $s(j) + s(N - j) = 9k$ and $s(5j) + s(5(N - j)) = 9k$.

The first is the nines complement. For the second, use $s(x) + s(y) = s(x + y) + 9c$, where $c$ is the number of carries when adding $x$ and $y$. Here $x + y = 5N = 4\underbrace{9\cdots9}_{k-1}5$, whose digit sum is $9k$. There are no carries:
- The last digits of $x = 5j$ and $y = 5(N - j)$ are 0 and 5 in some order, so they add to 5 with no carry.
- In each middle place the digits must add to 9 (no incoming carry, and 19 is too big for two digits), so again no carry.
- The leading place then adds to 4 with no carry.

So $c = 0$. $\square$

**Consequence.** $s(5(N-j)) - s(N-j) = -(s(5j) - s(j))$, so $t(N - j) = -t(j)$ for every $0 \le j \le N$.

**The symmetry.** For $0 \le i \le m_k$,
$$a(m_k + i) - a(m_k - i) = \sum_{j = m_k - i + 1}^{m_k + i} t(j).$$
The map $j \mapsto N - j$ sends this range to itself, since $N - (m_k - i + 1) = m_k + i$. It has no fixed point because $N$ is odd. So the terms cancel in pairs and the sum is 0. $\square$

The same argument with $i$ taken to $m_k + 1$ gives $a(N) = 0$, which is why $10^k - 1$ is always a zero of $a$ (the page's zero list has 9, 99, 999, …).

## Checks

- `sym.c` (C, direct prefix sums): $a(m_k - i) = a(m_k + i)$ for every $i$ and every $k \le 8$, and $a(10^k - 1) = 0$.
- `sym.gp` (PARI/GP, separate code): the same for $k \le 4$, and the first 26 terms match the page.
- `lem.py` (Python): the lemma itself for every $j \le 10^k - 1$, $k \le 6$.
- Not checked in Lean.

The page's other conjecture, the "three kinds of behaviors" of $F(b,i,j) = \sum_{k \le n} \operatorname{sign}(s_b(ik) - s_b(jk))$, is about limits and wasn't attempted.
