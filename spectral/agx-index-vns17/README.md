# AutoGraphiX index conjectures (VNS-17): Conjecture 4.4 is false as printed

Checked Nov 26 2026. Exhaustive search to 10 vertices, an exact argument, and a family scan to 30 vertices. Not posted anywhere.

## Source

Aouchiche et al., "Variable neighborhood search for extremal graphs 17" (AutoGraphiX conjectures on the index), Discuss. Math. Graph Theory, dmgt doi=1430, read through a fetch tool. Standing convention: G simple, connected, n ≥ 3. Notation: $\lambda_1$ the index, D the diameter, r the radius, $\bar d$ the average degree, α the independence number.

Definitions as the paper gives them (checked against the fetched text):

- $\mathrm{Bag}(p,q)$: $K_p$ with an edge uv replaced by a path $P_q$ whose ends are u and v, so $p+q-2$ vertices. Odd if q is odd.
- $\mathrm{Bug}(p,q_1,q_2)$: $K_p$ minus an edge uv, with paths $P_{q_1}$ at u and $P_{q_2}$ at v, so $p+q_1+q_2-2$ vertices.
- $PA(n,k)$: $K_{n-k}$ with k pendant vertices at one clique vertex.

## What was tested (every connected graph to 10 vertices, `vns.cpp`)

| Statement | Result to n = 10 |
|---|---|
| 4.1: max $\lambda_1 - \bar d$ at a pineapple | holds (n = 9, 10: PA(n,4), 1.110566 and 1.344852) |
| 4.2: $\lambda_1 + D \le n-1+2\cos\frac{\pi}{n+1}$ | holds, with equality |
| 4.3: max $\lambda_1 D$ at $\mathrm{Bug}(\lfloor n/2\rfloor+2,\lceil n/4\rceil,\lfloor (n+1)/4\rfloor)$ | holds for n ≤ 10 (n = 10: 28.916331, the bug) |
| $\lambda_1 - \alpha \ge \sqrt{n-1}-n+1$ | holds, with equality at the star |
| 4.4: max $\lambda_1 r$ at $\mathrm{Bag}(\lfloor n/2\rfloor+2,\lceil n/2\rceil)$ | **false at n = 4, 6, 7, 8**; holds at n = 5, 9, 10 |

The 4.1 statement for large n was proved by Tait–Tobin (arXiv 1606.01916).

## Conjecture 4.4 fails for every n ≡ 0 or 3 (mod 4), n ≥ 7

Write $p = \lfloor n/2\rfloor+2$ and $q = \lceil n/2\rceil$. When q is even (exactly n ≡ 0, 3 mod 4), the odd bag $\mathrm{Bag}(p+1,q-1)$, on the same n vertices, does better:

- $\lambda_1(\mathrm{Bag}(p,q)) \le \Delta = p-1$.
- $\mathrm{Bag}(p+1,q-1)$ properly contains $K_{p+1}-e$, whose index is $\frac{(p-2)+\sqrt{(p-2)^2+8p}}{2} = p$ exactly. The bag is connected, so its index is strictly above p.
- Both have radius $\lfloor (q+1)/2\rfloor$ (computed for every such n ≤ 200, `scan_bags.py`).

So $\lambda_1 r$ of the odd bag exceeds $(p-1)\lfloor (q+1)/2\rfloor \ge$ the conjectured value. At n = 11 the conjectured $\mathrm{Bag}(7,6)$ gives 17.352542 and $\mathrm{Bag}(8,5)$ gives 20.412951; at n = 12, 20.411157 against 23.462580. The scan to n = 30 (`scan_bags_out.txt`) shows the pattern throughout: the conjecture's bag is best among bags exactly when $\lceil n/2\rceil$ is odd.

Separately, for n = 4, 6, 7, 8 a radius-2 graph beats every bag: C₄ at n = 4 (product 4 vs 3), and $K_8$ minus a perfect matching at n = 8 (6-regular, so $\lambda_1 = 6$ and product 12, while the conjectured $\mathrm{Bag}(6,4)$ has $\Delta = 5$, so product at most 10; exhaustive value 9.548307). Exhaustive maxima: n = 6, 8.0 (`E]~o`); n = 7, 9.761798 (`F]~vo`); n = 8, 12.0 (`G]~v~w`).

## Reading

This looks like a slip in the printed formula rather than a deep failure: Hansen–Stevanović ("On bags and bugs", ENDM 19 (2005), full version in Discrete Appl. Math.) proved that for fixed radius r ≥ 3 the maximum index is attained by an odd bag, which points to $\mathrm{Bag}(p+1,q-1)$ whenever $\lceil n/2\rceil$ is even. I did not check whether they, or anyone later, also pointed out the parity issue in 4.4 itself. A corrected statement (the odd bag nearest $q \approx n/2$, for n ≥ 9) matches all data here.

## Files

- `inv.h`, `vns.cpp`: graph6 reader and the exhaustive pass (Eigen). Outputs `v9.txt`, `v10_0..3.txt` (n = 10 split in four with geng res/mod).
- `bb.py`: builds the conjectured bags and bugs and prints their values.
- `scan_bags.py`, `scan_bags_out.txt`: bags to n = 30 and the radius identity to n = 200.
