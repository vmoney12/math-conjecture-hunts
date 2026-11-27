# Akbari et al., energy of graphs with loops (arXiv 2304.05275), Conjecture 1: held to 10 vertices

Checked Nov 26 2026, about 23:00–23:15 UTC. Not posted anywhere. No proof; this is a computer check only.

## The conjecture (as read)

For a graph $G$ on $n$ vertices and $S \subseteq V$, let $G_S$ be $G$ with a loop at every vertex of $S$, with adjacency matrix $A + J_S$ ($J_S$ the diagonal 0/1 matrix of $S$). Its energy is $E(G_S) = \sum_i \lvert \lambda_i(A + J_S) - \lvert S\rvert/n \rvert$. **Conjecture 1:** for every simple graph $G$ there is $S$ with $E(G_S) > E(G)$.

$K_1$ is a trivial exception ($E = 0$ either way), so the check starts at $n = 2$.

## Results

- Every graph (connected or not) on 2 to 9 vertices: some $S$ gives $E(G_S) > E(G)$. For $n \le 8$ the smallest maximum gain $\max_S E(G_S) - E(G)$ is at $K_n$: $0.1231$ ($n=4$), $0.0990$, $0.0828$, $0.0711$, $0.0623$ ($n=8$).
- All 274,668 graphs on 9 vertices have maximum gain above $0.05$ (`lp9.txt`), and all 12,005,168 graphs on 10 vertices have maximum gain above $0.04$ (`lp10.txt`). $K_9$ and $K_{10}$ give $0.0554$ and $0.0499$.
- For $K_n$ the maximum gain is about $1/(2n)$ ($0.04988, 0.04536, 0.04160$ at $n = 10, 11, 12$), so it stays positive but shrinks.

## Method

`lp2.cpp` reads graph6 from `nauty-geng`, computes $E(G)$, then tries every nonempty $S$ (with Eigen eigenvalues), stopping early once the gain passes a threshold $T$. Graphs at or below $T$ would be printed with their exact maximum gain; none were. `lp.cpp` is the slower version without early exit, used for $n \le 8$.

## Literature check

Only the arXiv paper's statement was read. Not searched further for later proofs.
