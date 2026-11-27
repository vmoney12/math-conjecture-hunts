# Erey's Question 4.1 on average dominating set size: the answer is no ($P_4$)

## Statement

A. Erey, "On the average order of a dominating set of a forest", arXiv 2104.00600 (Discrete Math. 2022), Question 4.1:

> In every graph $G$ (which is not a disjoint union of stars or empty graphs) does there exist a non-pendant edge $e$ of $G$ such that $\operatorname{avd}(G) < \operatorname{avd}(G\setminus e)$?

Here $\operatorname{avd}(G)$ is the average size of all dominating sets of $G$, and a pendant edge is an edge with a leaf endpoint. The paper notes that a yes answer would prove Beaton and Brown's conjecture $\operatorname{avd}(G)\le 2n/3$ for all graphs without isolated vertices.

## Counterexample

The path $P_4 = 1\!-\!2\!-\!3\!-\!4$ is not a union of stars, and its only non-pendant edge is $23$.

- $P_4$ has 9 dominating sets: 4 of size 2 ($\{1,3\},\{1,4\},\{2,3\},\{2,4\}$), all 4 of size 3, and 1 of size 4. So $\operatorname{avd}(P_4)=\frac{8+12+4}{9}=\frac{8}{3}$.
- $P_4\setminus 23 = 2K_2$. Each $K_2$ has dominating sets of sizes 1, 1 and 2, so $\operatorname{avd}(K_2)=\frac43$, and avd adds over components: $\operatorname{avd}(2K_2)=\frac83$.

The two values are equal, so no non-pendant edge strictly raises avd.

## Computer check

`avd.py` enumerates all dominating sets of every graph in networkx's atlas (all graphs up to 7 vertices) and compares exactly with fractions. `avd2.py` counts the failures:

| $n$ | graphs that are not star forests | no non-pendant edge strictly raises avd | of these, connected | fail even with $\le$ |
|---|---|---|---|---|
| 4 | 6 | 1 | 1 | 0 |
| 5 | 27 | 2 | 1 | 0 |
| 6 | 145 | 7 | 4 | 0 |
| 7 | 1029 | 14 | 5 | 0 |

In every failure the best non-pendant edge leaves avd exactly unchanged. So the weak version (some non-pendant edge with $\operatorname{avd}(G\setminus e)\ge\operatorname{avd}(G)$) still holds up to 7 vertices; a separate screen found the same up to 10 vertices. The weak version would not by itself give the $2n/3$ bound the way the strict version was meant to.
