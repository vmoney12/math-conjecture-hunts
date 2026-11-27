# Lemma: for 0 <= j <= N = 10^k - 1, ds(5j) + ds(5(N - j)) = 9k and ds(j) + ds(N - j) = 9k. Separate code path (Python).
import sys
def ds(x): return sum(map(int, str(x)))
for k in range(1, 7):
    N = 10**k - 1
    bad = sum(1 for j in range(N + 1) if ds(5*j) + ds(5*(N-j)) != 9*k or ds(j) + ds(N-j) != 9*k)
    print(k, "lemma failures:", bad)
