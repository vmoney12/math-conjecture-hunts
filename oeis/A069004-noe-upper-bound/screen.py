import numpy as np, math, sys
N = int(sys.argv[1]); thr = float(sys.argv[2])
# smallest prime factor sieve
spf = np.zeros(N+1, dtype=np.int32)
for p in range(2, int(N**0.5)+1):
    if spf[p] == 0:
        m = spf[p*p::p]; m[m == 0] = p; spf[p*p::p] = m
idx = np.nonzero(spf == 0)[0]; spf[idx] = idx  # primes
isp = np.zeros(N+1, bool); isp[2:] = (spf[2:] == np.arange(2, N+1))
pi = np.cumsum(isp)
F = np.ones(N+1)
for p in np.nonzero(isp)[0]:
    if p == 2: continue
    f = (p-1)/(p-2) if p % 4 == 1 else (p-1)/p
    F[p::p] *= f
n = np.arange(N+1, dtype=float)
pred = np.zeros(N+1)
n2 = n[10:]
pred[10:] = 1.3728 * F[10:] * n2 / (2*np.log(n2) + 0.2639) / pi[10:]
sel = np.nonzero(pred >= thr)[0]
print(len(sel), 'candidates; max pred', pred.max(), 'at', pred.argmax())
np.save('cand.npy', sel)
print(sel[:40])
