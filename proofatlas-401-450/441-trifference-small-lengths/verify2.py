# Second independent check (numpy, arithmetic test): three symbols a,b,c in {0,1,2} are all distinct
# iff a+b+c = 3 and a*b*c... use: distinct iff {a,b,c}={0,1,2} iff (a-b)(b-c)(c-a) != 0.
import sys, numpy as np, itertools
W=np.array([[int(ch) for ch in l.strip()] for l in open(sys.argv[1]) if l.strip()])
M,n=W.shape
assert len({tuple(r) for r in W})==M
ok=True
for i in range(M):
    for j in range(i+1,M):
        a=W[i]; b=W[j]; c=W[j+1:]
        prod=(a-b)[None,:]*(b[None,:]-c)*(c-a[None,:])
        sep=(prod!=0).any(axis=1)
        if not sep.all(): ok=False; print("bad triple", i, j, j+1+np.nonzero(~sep)[0][0]); break
    if not ok: break
print(M, n, "OK" if ok else "FAIL")
