# Wu–Ma–Lai coefficient lower bounds for cubic flow polynomials: held (Questions 1 and 2)

## Source

T. Wu, S. Ma, H.-J. Lai, "Improved bounds for the coefficient of flow polynomials", arXiv 2502.12773. The conclusion asks two questions. Write $F(G,t)=\sum_i c_i t^i$ for a connected bridgeless cubic graph on $n$ vertices.

- **Question 1:** for every connected bridgeless cubic graph, is $b_i\le|c_i|$ for all $i$, where $\sum_i b_i t^i=(t+1)(t+2)^{n/2}$?
- **Question 2:** for every simple connected bridgeless cubic graph, is $b_i\le|c_i|$ for all $i$, where $\sum_i b_i t^i=(t+1)(t+2)^{n/2-2}(t+3)^2$?

The paper proves both bounds when all flow roots are real (Theorems 1.4 and 1.5). The questions ask whether the real-root hypothesis can be dropped. The authors report checking Theorems 1.4 and 1.5 on cubic graphs with 10 and 12 vertices.

## Result

Both held, with no exceptions in the range below beyond the boundary case at $n=4$.

- **Question 2:** every simple connected bridgeless cubic graph with $6\le n\le 22$ satisfies it. That is 7,187,627 graphs at $n=22$, and 7,729,771 for $n\le 22$ in total. For each $n\ge 8$, exactly one graph meets the bound with equality. That graph has $F=(t-1)(t-2)^{n/2-2}(t-3)^2$, so it is the paper's $G^*$, and the equality holds in every coefficient. Every other graph is strictly above the bound at the constant term or elsewhere.
- **Question 1:** every connected loopless bridgeless cubic multigraph with $n\le 18$ satisfies it. That is 340,416 multigraphs at 18, which matches OEIS A005967 with bridged ones included. For simple graphs, Question 1 follows from Question 2.
- **Multigraphs follow from simple graphs.** A digon $uv$ whose other edges go to $a$ and $b$ can be replaced by the edge $ab$. This gives $F(G)=(t-2)F(G')$, and $b^{(n)}(t)=(t+2)b^{(n-2)}(t)$. Since multiplying by $t+2$ preserves coefficientwise $\ge$, Question 1 for a multigraph reduces to its simple digon-free core. So Question 1 holds for every cubic multigraph whose fully reduced core has at most 22 vertices.

### The boundary case $n=4$

Theorem 1.5 and Question 2 state no lower limit on $n$. At $n=4$ the bound is $(t+1)(t+3)^2=t^3+7t^2+15t+9$. But $K_4$ is simple, cubic and real-rooted, with
$$F(K_4,t)=(t-1)(t-2)(t-3)=t^3-6t^2+11t-6,$$
so $6<7$ and $6<9$. The theorem as written is false at $n=4$. This looks like a missing hypothesis $n\ge 6$: the paper's $G^*$, with two roots equal to 3, needs at least 6 vertices. So we do not count it as a real counterexample.

## Method

- `flowcoef.c` computes the exact flow polynomial with the same frontier DP as the Jackson and Woodall checks. It also reads nauty's multigraph text format. It checks the alternating signs, $|c_i|\ge b_i$ for both bounds, and records the smallest ratio $|c_i|/b_i$ below the leading term.
- The simple graphs came from `nauty-geng -c -d3 -D3 n`. At $n=22$ we reused the saved geng output from the golden-inequality run.
- The multigraphs came from `nauty-geng -c -d1 -D3 n | nauty-multig -T -r3 -m3`.
- `summary.txt` has the counts for each $n$.
