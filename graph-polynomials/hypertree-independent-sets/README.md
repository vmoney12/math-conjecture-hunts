# Galvin–Sharpe, arXiv 2409.15555 (Australas. J. Combin. 94 (2026) 93–121), Question 1.10

Q1.10: is the strong independent set sequence of a (uniform) linear hypertree unimodal? Weak version? Can the $O(\sqrt n)$ gap in Corollary 1.8 (uniform hypercombs $C_{n,l}$, $l\ge3$) be removed? Item 1 includes ordinary forests (the Alavi–Malde–Schwenk–Erdős question; arXiv 2610.07943, Oct 2026, claims a proof that all forests are unimodal, unrefereed and AI-assisted with Lean), so only families were tested.

## Hypercombs $C_{n,l}$
- `comb.py`: exact transfer DP over the comb (python-flint), checked against brute force (`brute.py`, $l=3,4$, $n=2..4$) and against the paper's recurrence $C_n=(1+(l-1)x)\big((1+(l-2)x)C_{n-1}+xC_{n-2}\big)$ for every $n$ run.
- `comb2.py`: unimodal and log-concave for every $3\le l\le12$, $2\le n\le1200$ (paper checked unimodality for $n\le500$). Smallest ratio $c_k^2/(c_{k-1}c_{k+1})$ is about $1.0017$ at $n=1200$, decaying like $1+c/n$, never below 1.
- `roots.py`: not real-rooted (about half the roots are real), so real-rootedness can't give log-concavity; data supports removing the gap but proves nothing.

No counterexample. Not relayed.
