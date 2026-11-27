# Independent check: OR of the exhaustive per-tree enumeration (swp.c over nauty gentreeg, every tree with n <= 30)
# against the DP union on [1, 121799]. Trees with n >= 31 have SW_4 >= SW_4(S_31) = 121800, so this window is complete.
import numpy as np, glob
X = 121799
acc = np.zeros(X+1, bool); files = sorted(glob.glob('exp/*.bits'))
for f in files:
    b = np.fromfile(f, dtype=np.uint64)
    acc |= np.unpackbits(b.view(np.uint8), bitorder='little')[:X+1].astype(bool)
dp = np.load('k4_union_X1e6.npy')[:X+1].astype(bool)
mis = np.nonzero(acc[1:] != dp[1:])[0] + 1
exc = np.nonzero(~acc[1:])[0] + 1
print(f"{len(files)} files; window 1..{X}: exhaustive attained {acc[1:].sum()}, DP attained {dp[1:].sum()}, mismatches {len(mis)} {mis[:10]}")
print(f"exhaustive non-values in window: {len(exc)}, largest {exc.max()}, smallest {exc.min()}")
ref = [int(x) for x in open('k4_exceptions_le_1e6.txt').read().split() if x.isdigit()]
print("matches exceptions file:", sorted(ref) == exc.tolist(), "file count", len(ref))
