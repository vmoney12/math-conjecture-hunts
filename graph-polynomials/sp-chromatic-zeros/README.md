# Chromatic zeros of series-parallel graphs near q = 1

**Conjecture 1** (Bencs–Huijben–Regts, arXiv 2204.10038): for every series-parallel graph $G$ and every $q$ with $0<|q-1|\le 5/27$, the chromatic polynomial satisfies $Z(G;q)\neq 0$.

- *What they prove:* the smaller punctured disk $|q-1|<7-4\sqrt3\approx0.0718$ is zero-free, along with an open set around $(0,32/27)$.
- *Tightness:* $1+5/27=32/27$, and zeros accumulate at $32/27$.

## Outcome: HELD (numerical evidence, no counterexample)

**Setup.** Write $y_G=a/b$, where $a$ counts colourings with the two terminals in the same colour (per colour) and $b$ counts them in a fixed pair of distinct colours. Then:

- an edge has $y=0$;
- parallel composition multiplies $y$;
- series composition multiplies $x=f_q(y)$, where $f_q(y)=1+q/(y-1)$ is an involution;
- $Z(G;q)=0$ exactly when $y_G=1-q$.

If some graph has $|y_G(q_0)|>1$, zeros accumulate at $q_0$.

**Small graphs** (`spenum.py`). I generated all ratio classes of two-terminal series-parallel graphs up to 18 edges (46,000 classes at 18 edges). No zero with $q\neq1$ lies within 0.28 of 1. The closest zeros are real and drift slowly down toward $32/27$; the closest seen is 1.2899 at 18 edges.

**Repeated families** (`fam.py`, `cusp.py`). Family $(k,l)$ is the map $y\mapsto f(f(y^k)^l)$, iterated from an edge, with $k,l\le 8$.

- No escape occurs anywhere in the disk on 9 radii × 61 angles.
- Near $32/27$, the escape region of the diamond family is a cusp along the real ray. Its angular half-width is about $0.044\pi$ at distance $10^{-2}$ and shrinks like $\sqrt\rho$. It never enters the disk; 7,602 tests were run with radii down to $10^{-4}$.

**Mixed compositions** (`explore.py`). A random breadth-first closure under both operations ran 12 rounds with up to 20,000 values per round.

- *Inside the disk* (radius up to 0.1845, angles $0$ to $\pi/4$): the largest $|y|$ or $|x|$ reached is 0.30, far below 1.
- *Just outside* (radius 0.25): it escapes only on the real axis.
- *Further out* (radius 0.4): it escapes for angles up to about $0.29\pi$.

So the disk looks tight only at $32/27$, with plenty of room elsewhere.
