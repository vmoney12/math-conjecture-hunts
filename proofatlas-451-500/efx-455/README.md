# Rank 455: existence of EFX allocations, additive goods (counterexample search)

**Question.** Does every instance with $n$ agents and additive valuations $v_i:2^{M}\to\mathbb R_{\ge0}$ admit a complete allocation $X=(X_1,\dots,X_n)$ that is EFX? EFX means that for all $i\ne j$ and all $g\in X_j$,
$$v_i(X_i)\ \ge\ v_i(X_j\setminus\{g\}).$$

**Frontier in print (checked Nov 26, 2026).**
- EFX exists for $n\le 3$ (Chaudhury–Garg–Mehlhorn).
- It exists for any $n$ when $m\le n+3$.
- It exists for $n=4$, $m\le 9$, by computer-assisted proof (Alkassar–Fouz–Mehlhorn, arXiv 2608.08590).
- Counterexamples are known for submodular valuations (Mackenzie–Suzuki, arXiv 2605.06451), for monotone valuations (Akrami et al., arXiv 2604.18216) and for additive *chores* (He–Tao, arXiv 2606.08872). None is known for additive goods.
- The smallest open sizes are therefore $(n,m)=(4,10)$ and $(5,9)$. This search targeted those two.

**Searches (all no counterexample).** Each one enumerates all $n^m$ complete allocations per evaluated instance.

| round | method | sizes | instances evaluated | best value |
|---|---|---|---|---|
| 1 | annealing on $\min_X \max_{i\ne j,g} [v_i(X_j\setminus g)-v_i(X_i)]$, real values | 4×10, 5×9 | ~255k | normalisation artefact (see tally) |
| 2 | same objective, values in $[1,100]$, each agent scaled to sum 1 | 4×10, 5×9 | ~190k | $0$ (EFX with ties), never $>0$ |
| 3 | LP cutting planes from round-2 bests | 4×10, 5×9 | 93 LP iterations | stalls at margin $0$ |
| 4–5 | annealing to minimise the **number** of EFX allocations, integer values $\le 8,30,100,1000$ | 4×10, 5×9 | ~665k | 8 (4×10), 5 (5×9) |
| 6 | tabu over every single-entry change | from the 4 lowest-count instances | — | no change |

**Why it stalls.**
- In the LP, two allocations that swap $X_j\setminus\{g\}$ and $X_i$ between the same agent give constraints that add to $0\ge 2t$. Fixing one envy triple per allocation therefore cannot work; the search needs a disjunctive (SMT-style) method like the one in arXiv 2608.08590.
- In the counting search, the lowest-count instances (for example `lowest_5x9_instance.txt`, which has 5 EFX allocations) all contain a good that every agent values least. That good can be added to any bundle without breaking EFX, so the count cannot fall below $n$ this way.

**Files.**
- `efx_sa.c`, `efx_cls.c`: annealing.
- `efx_enum.c`: lists near-EFX allocations.
- `efx_lp.py`: LP push.
- `efx_cnt.c`, `efx_tabu.c`: count minimisation.
- `verify_efx.py`: an independent exact-rational brute-force checker, for any future candidate.
