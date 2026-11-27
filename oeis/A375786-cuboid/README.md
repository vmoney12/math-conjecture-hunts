# A375786: proof of Huber's cuboid conjecture

**Status when checked (Nov 26, 2026):** the entry still states this as a conjecture ("checked up to a(1000)"). No proof found on the entry, on arXiv, or in a web search. Not checked in Lean.

## Statement

$a(n)$ is the least volume $abc$ of an integer cuboid $a \le b \le c$ with surface $6n^2$, i.e. $ab+bc+ca = 3n^2$.
Conjecture (Huber, 2024): the cuboid with the smallest $a$ (ties: smallest $b$) has the least volume.

## Proof

Fix $a$ and put $M = a^2 + 3n^2$, $d = a+b$, $e = a+c$. Then $de = M$ and the cuboids with first edge $a$ are exactly the factorizations $M = de$ with $2a \le d \le \sqrt{M}$. Their volume is

$$V = a(d-a)(e-a) = a\left(M - a(d+e) + a^2\right).$$

Since $d + M/d$ is decreasing on $(0, \sqrt{M}]$, for fixed $a$ the volume is least at the smallest feasible $d$, i.e. the smallest $b$. Also $d + e \le 2a + M/(2a)$, so every cuboid with first edge $a$ has

$$V \ge a\left(\tfrac{M}{2} - a^2\right) = \frac{a(3n^2 - a^2)}{2} =: f(a),$$

and $f$ is increasing for $a \le n$ (always $a \le n$, since $3a^2 \le 3n^2$).

* **$n$ odd.** $3n^2 + 1 \equiv 4 \pmod 8$, so $a = b = 1$, $c = \frac{3n^2-1}{2}$ works, with $V = \frac{3n^2-1}{2} < 3n^2 - 4 = f(2)$ for $n \ge 2$.
* **$n$ even, $3n^2+1$ composite.** $a = 1$ works; with $p$ the least prime factor of $M = 3n^2+1$, $V = (p-1)(M/p - 1) \le (\sqrt{M} - 1)^2 < 3n^2 - 4 = f(2)$ for $n \ge 2$.
* **$n$ even, $3n^2+1$ prime.** $a = 1$ is impossible. $a = b = 2$, $c = \frac{3n^2-4}{4}$ works, with $V = 3n^2 - 4 < \frac{9n^2 - 27}{2} = f(3)$ for $n \ge 4$; $n = 2$ is the cube.

In every case the smallest feasible $a$ (with its smallest $b$) beats the lower bound for every larger $a$, which proves the conjecture. $\blacksquare$

## Closed form (a by-product)

$$a(n) = \begin{cases} \dfrac{3n^2-1}{2} & n \text{ odd},\\[4pt] (p-1)\left(\dfrac{3n^2+1}{p} - 1\right) & n \text{ even}, \ 3n^2+1 \text{ composite}, \ p = \text{least prime factor},\\[4pt] 3n^2 - 4 & n \text{ even}, \ 3n^2+1 \text{ prime}.\end{cases}$$

## Check

`check.c` computes $a(n)$ by brute force over all cuboids and compares it with the cuboid of smallest edge and with the closed form: all three agree for every $n \le 3000$ (and the conjecture was checked exhaustively to $n = 6000$ earlier). The values match the entry's data.
