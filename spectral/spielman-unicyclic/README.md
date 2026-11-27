# Ma–Tang–Wang–Zheng, Remark 3.7: best bound for λ2/λn on unicyclic graphs (data only)

Nov 26 2026. This is computer data, not a proof. Nothing has been posted.

Source: J. Ma, Q. Tang, Y. Wang, Z. Zheng, "On Spielman's Laplacian eigenratio conjecture and related problems", arXiv 2604.17907 (Apr 2026). Theorem 1.3 proves that λ2/λn ≤ 9/(4n) for unicyclic graphs with n ≥ 6. Remark 3.7 says: "It would be interesting to determine the optimal upper bound for unicyclic graphs." It notes that S_n^+ (a star plus one edge between two leaves) reaches 1/n. Here λ are the Laplacian eigenvalues in ascending order.

## Exhaustive search: all connected unicyclic graphs (`nauty-geng -c n n:n`), n = 6..18

| n | max λ2/λn | maximiser | runner-up |
|---|---|---|---|
| 6 | 1/4 | C_6 | 1/6 (S_6^+) |
| 7 | 0.19806 | C_7 | 1/7 |
| 8 | 0.14645 | C_8 | 1/8 |
| 9 | 0.12061 | C_9 | 1/9 |
| 10–18 | exactly 1/n | S_n^+, unique | ≤ 0.0975 (n = 10), 0.0420 (n = 18) |

So in this range the best bound is max{1/n, λ2(C_n)/λn(C_n)}. The cycle gives the maximum up to n = 9, and S_n^+ is the only maximiser from n = 10 to 18. The gap to the runner-up widens as n grows. This points to the optimal bound being exactly 1/n for every n ≥ 10. I have not proved that, and I didn't find a short argument. The cut-vertex bound λ2 ≤ 1 together with λn ≥ Δ + 1 settles only Δ = n − 1.

Files:
- `ratio.cpp`: reads graph6 and computes the Laplacian with Eigen, keeping the top ratios.
- `search.log`: the raw output.
- The maximisers' graph6 codes were checked with networkx to be isomorphic to S_n^+ (n = 10, 14, 18) and to C_n (n = 6, 9).
