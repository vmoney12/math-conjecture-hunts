# Suvagiya, minimum spectral radius of signed $C_n(1,2)$ (arXiv 2607.18334): held for every even $n$ up to 28

Checked Nov 26 2026, about 22:55–23:15 UTC. Not posted anywhere. Computer check only; no proof.

## The conjecture (as read)

The paper was read only through a summary page on pith.science, not the arXiv text. As summarised there: for even $n$, the minimum of the spectral radius $\rho(A_\sigma)$ over all signings $\sigma$ of the circulant $C_n(1,2)$ (equivalently over switching classes) is
$$\rho_-(n) = 2\sqrt{\cos^2(\pi/n) + \cos^2(2\pi/n)},$$
and the author checked $n = 8, \dots, 18$ by enumeration.

## Result

For every even $n$ from 8 to 30, the minimum over all switching classes equals $\rho_-(n)$ to about $10^{-14}$, no class goes below it, and exactly 2 classes attain it (`sc2_out_20_30.txt`; $n \le 18$ from earlier runs of the same program). Values: $2.722402271489$ ($n=18$), $2.742288646613$ (20), $2.757080523469$ (22), $2.768375418932$ (24), $2.777192050644$ (26), $2.784204295695$ (28), $2.789872061001$ (30).

Odd $n$ is not part of the statement, and there the minimum is larger than $\rho_-(n)$ ($2.6703$ against $2.4247$ at $n = 9$; $2.7487$ against $2.5521$ at $n = 11$).

## Method

- One representative per switching class: fix the spanning path $0, 1, \dots, n-1$ with sign $+1$ and choose the signs of the $n+1$ remaining edges ($(n-1,0)$ and $(i, i+2)$), giving $2^{n+1}$ signings.
- Prune: for any vector $x$, $\lVert A_\sigma x\rVert^2/\lVert x\rVert^2 \le \rho(A_\sigma)^2$. A few power-iteration steps give such an $x$; if the quotient exceeds $\rho_-^2 + 10^{-9}$, the class is above $\rho_-$ and is skipped. Only a few hundred classes per $n$ need a full eigenvalue computation (`eig_computed` in the output).
- `sc2.cpp` (OpenMP, Eigen). `sc.cpp` is the first version with a weaker prune.

## Literature check

Only the pith.science summary was read; the arXiv text was not opened. Treat the exact wording of the conjecture as unconfirmed.
