import sys
from collections import Counter
for f in sys.argv[1:]:
    C=[l.strip() for l in open(f) if l.strip()]
    D=Counter(sum(a!=b for a,b in zip(x,y)) for i,x in enumerate(C) for y in C[i+1:])
    print(f, len(C), dict(sorted(D.items())))
