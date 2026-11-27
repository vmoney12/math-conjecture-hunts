# extend a code by appending coordinates given by random linear functionals of the codeword (mod 3)
import sys, random
src=sys.argv[1]; k=int(sys.argv[2]); seed=int(sys.argv[3]); out=sys.argv[4]
W=[l.strip() for l in open(src) if l.strip()]; n=len(W[0]); random.seed(seed)
from collections import Counter
for _ in range(1000):
    A=[[random.randrange(3) for _ in range(n)] for _ in range(k)]
    ext=[''.join(str(sum(a[i]*int(w[i]) for i in range(n))%3) for a in A) for w in W]
    if all(min(Counter(e[j] for e in ext).values())==len(W)//3 for j in range(k)) and (k==1 or len(set(ext))==9): break
open(out,'w').write("\n".join(w+e for w,e in zip(W,ext))+"\n")
from verify import check
print(out, len(W), len(W[0])+k, check([w+e for w,e in zip(W,ext)])[0])
