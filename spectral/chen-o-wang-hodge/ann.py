import numpy as np, itertools, sys, random, math, time
from k2 import nus
n, k, secs, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
random.seed(seed)
S = list(itertools.combinations(range(n), k+2))
best = -1e9; bestF = None
t0 = time.time(); restarts = 0
while time.time() - t0 < secs:
    restarts += 1
    p = random.uniform(0.05, 0.6)
    cur = set(s for s in S if random.random() < p) or {S[0]}
    a, b, _ = nus(n, sorted(cur), k); val = a - b
    T = 0.3
    for it in range(1500):
        s = random.choice(S)
        new = set(cur); new.symmetric_difference_update([s])
        if not new: continue
        a, b, _ = nus(n, sorted(new), k); v = a - b
        if v >= val or random.random() < math.exp((v - val) / T):
            cur, val = new, v
            if val > best + 1e-12:
                best, bestF = val, sorted(cur)
                print(f"t={time.time()-t0:.0f}s best diff={best:+.9f} nu_k={a:.6f} nu_k-1={b:.6f} |F|={len(cur)}", flush=True)
        T *= 0.997
print("restarts", restarts, "best", best, "F", bestF)
