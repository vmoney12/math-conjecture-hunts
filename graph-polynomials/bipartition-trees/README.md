# Does the bipartition polynomial distinguish trees? (search, held to 25 vertices)

Dod, Kotek, Preen and Tittmann (arXiv 1702.03546, Section 6) ask: "Is the bipartition polynomial able to distinguish all nonisomorphic trees?" They checked trees with fewer than 19 vertices.

Result: no two nonisomorphic trees with the same number of vertices, up to 25 vertices, have the same bipartition polynomial. At 25 vertices that is all 104,636,890 trees.

Method. Summing over $F$ vertex by vertex gives
$$B(G;x,y,z)=\sum_{W\subseteq V}x^{|W|}\prod_{u\notin W}\Big(1+y\big((1+z)^{d_W(u)}-1\big)\Big),$$
where $d_W(u)$ is the number of neighbours of $u$ in $W$. For a rooted tree this is a DP with three values per vertex: in $W$; out of $W$ with the parent out; and out of $W$ with the parent in. `bipart.c` evaluates it exactly modulo $p=2^{61}-1$ at two fixed random points. Equal polynomials give equal hashes, so a run with no repeated hash means no two trees share a polynomial. A repeat would still need an exact check. `brute.py` compares the program with the original definition (sums over $W$ and $F\subseteq\partial W$) on all 48 trees up to 8 vertices. The pipeline is `nauty-gentreeg -q n | bipart | sort | uniq -d`.
