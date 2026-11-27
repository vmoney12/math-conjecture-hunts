# Connected domination polynomials are not always log-concave

## The open problem

P. Shao and C. Zhao, *On the Roots of Connected Domination Polynomials*, arXiv:2609.06569 (v5, Sept 2026), Section 5.2, Open Problem 4: "The unimodality and log-concavity of connected domination polynomials are likewise open (compare Beaton and Brown [14])."

For a connected graph $G$,
$$D_c(G,x)=\sum_k d_c(G,k)\,x^k,$$
where $d_c(G,k)$ is the number of connected dominating sets of size $k$, meaning dominating sets $S$ for which $G[S]$ is connected.

This is posed as an open question, not as a conjecture, so the result below answers it rather than refuting a claim. We checked the four papers most likely to address the question (Beaton–Brown arXiv:2012.11813, arXiv:2601.14494, arXiv:2605.02193, arXiv:2603.17114). None of them discusses connected domination polynomials.

## Result

- **Log-concavity fails.** Of the 11,716,571 connected graphs on 10 vertices, exactly 27 have a connected domination sequence that is not log-concave. They are listed in `nonlogconcave_connected_n10.txt` (graph6, then $d_c(G,0),\dots,d_c(G,10)$).
- **Smallest size.** Every connected graph on at most 9 vertices has a log-concave sequence, so 10 vertices is the smallest order where this happens.
- **Unimodality holds so far.** Every connected graph on at most 10 vertices has a unimodal connected domination sequence.

**Example.** The graph `I?`DvH[}_` has edges
$$06, 09, 04, 07, 15, 17, 18, 19, 26, 27, 29, 36, 38, 39, 46, 48, 49, 57, 58, 69$$
(vertices $0$ to $9$, where for instance $06$ is the edge between vertices $0$ and $6$) and
$$D_c(G,x)=x^2+8x^3+65x^4+156x^5+179x^6+116x^7+45x^8+10x^9+x^{10}.$$
Log-concavity fails at $k=3$, since $8^2=64<1\cdot 65$. The only connected dominating pair is $\{6,9\}$.

The failures all have the same shape, with a very small $d_c(G,\gamma_c)$ at the bottom of the sequence. The smallest non-log-concave ordinary domination polynomial (Beaton–Brown, 9 vertices) fails in the same way.

## How it was checked

1. `conndom.c` enumerates all vertex subsets of every connected graph from nauty's `geng -c`. It builds the dominated set incrementally and tests connectivity by BFS inside the subset. It was checked against networkx brute force on 60 random connected graphs with no mismatches. The graph totals match the known counts of connected graphs (OEIS A001349).
2. `verify.py` recounts all 27 graphs independently with networkx (`is_dominating_set` and `is_connected` on every subset) and confirms each sequence and its failure of log-concavity. Run it with `python3 -I verify.py`.

Nothing has been posted anywhere.
