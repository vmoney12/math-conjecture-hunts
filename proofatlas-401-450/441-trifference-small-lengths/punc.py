import sys, itertools
C=[l.strip() for l in open(sys.argv[1]) if l.strip()]; n=len(C[0])
best1=max((sum(w[j]!=s for w in C),j,s) for j in range(n) for s in "012")
print("single puncture: n-1 =",n-1,"size",best1)
best2=max((sum(w[j]!=s and w[k]!=t for w in C),j,s,k,t) for j in range(n) for k in range(j+1,n) for s in "012" for t in "012")
print("double puncture: n-2 =",n-2,"size",best2)
