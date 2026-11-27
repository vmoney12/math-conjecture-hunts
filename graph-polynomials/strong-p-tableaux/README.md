# Strong P-tableaux and e-coefficients (Siegl, arXiv 2509.02841 v3)

**Conjectures tested** (P any (3+1)-free poset, $c^P_\lambda$ the coefficient of $e_\lambda$ in $X_{\mathrm{inc}(P)}$):

- **Conj 1.3:** $\#\mathrm{strongST}_P(\lambda)\le c^P_\lambda$.
- **Conj 1.4:** if $\mathrm{strongST}_P(\lambda)=\varnothing$ then $c^P_\lambda=0$.

The paper reports checks only for natural unit interval orders: up to 10 elements, and up to 8 on the author's own machine. General (3+1)-free posets that are not (2+2)-free were not checked there.

## Outcome: both HELD for every (3+1)-free poset with at most 9 elements

| $n$ | (3+1)-free posets | not (2+2)-free | violations |
|---|---|---|---|
| 4 | 15 | 1 | 0 |
| 5 | 49 | 7 | 0 |
| 6 | 173 | 41 | 0 |
| 7 | 639 | 210 | 0 |
| 8 | 2,469 | 1,039 | 0 |
| 9 | 9,997 | 5,135 | 0 |

Every partition $\lambda\vdash n$ was checked for each poset.

## Method

**Generation.** Posets come from nauty's `genposetg`, all of them up to isomorphism, with duals included automatically. The (3+1)-free ones are kept.

**Counting tableaux** (`strong.py`). All standard P-tableaux are enumerated, using English shape $\lambda$:

- columns are strict P-chains;
- no row has an entry $>_P$ its right neighbour.

A tableau is strong when, for every pair of adjacent columns, each connected component of $\mathrm{inc}(P)$ on their union has no more right-column entries than left-column entries.

**Computing $c^P_\lambda$.** The e-coefficients come from the stable-partition count (`epos.c`, in the FHM folder).

## Validation

- Reproduces the paper's Figure 5: for $P_m$ with $m=(0,0,1,1,3,4,5)$ and $\lambda=(3,2,2)$, exactly 2 of the standard tableaux are strong.
- Gasharov check: $\sum_\lambda \#\mathrm{ST}_P(\lambda)\,f^\lambda=n!$ holds for every poset.
- Two-column shapes: $\#\mathrm{strongST}=c$ in every case, matching the paper's Lemma 3.12.
