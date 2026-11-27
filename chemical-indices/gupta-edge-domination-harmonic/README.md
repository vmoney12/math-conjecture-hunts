# Edge domination number versus harmonic index for graphs of maximum degree at most 4 (Gupta, Conjecture 1): holds for every graph up to 14 vertices

Nov 26 2026, about 2:44 PM ET (the n ≤ 13 part was done earlier, Nov 25). Not posted anywhere.

## The conjecture

Gupta, arXiv 2606.15761, Conjecture 1: every connected graph $G$ with maximum degree at most 4 has $\mu^*(G)\le H(G)$, where $\mu^*$ is the edge domination number (the fewest edges of a maximal matching) and $H(G)=\sum_{uv\in E}\frac{2}{d_u+d_v}$ is the harmonic index.

## Result

- **Every connected graph with maximum degree at most 4 and $n\le14$ satisfies it.** At $n=14$ that is 748,592,936 graphs (nauty `geng -c -D4`, 4 parts): no counterexample, no equality, and the largest ratio $\mu^*/H$ is $0.9767$ (graph6 `M??CA?_C?O?_{?r??`).
- Equality occurs only at small orders: $n=4$ ($C_4$ and $K_4$), $n=6$ ($K_{3,3}$), $n=8$ ($K_{4,4}$) and one graph at $n=9$.
- Annealing at $n=16$, $20$, $24$ (earlier run) found no graph with $\mu^*-H$ above $-0.51$.

## Checks

- `code/hm.c` computes $\mu^*$ exactly by branch and bound and $H$ in exact integer arithmetic (denominator 840).
- `code/check.py` recomputes both in networkx with exact fractions and a brute-force search over all matchings; the two agreed on the small orders.

## Files

- `code/hm.c`, `code/check.py`, `code/run13.sh`, `code/run14.sh`
- `results/exhaustive_n13_n14.txt`
