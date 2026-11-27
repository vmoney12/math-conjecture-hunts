# high-precision ranking of all theta and infinity digraphs at alpha near 1 (float cannot separate them there)
import mpmath as mp, sys
mp.mp.dps=60
def theta(a,b,c):
    n=a+b+c+2; arcs=[]; nxt=2
    for L in (a,b):
        prev=0
        for _ in range(L): arcs.append((prev,nxt)); prev=nxt; nxt+=1
        arcs.append((prev,1))
    prev=1
    for _ in range(c): arcs.append((prev,nxt)); prev=nxt; nxt+=1
    arcs.append((prev,0)); return n,arcs
def infty(k,l):
    n=k+l+1; arcs=[]; nxt=1
    for L in (k,l):
        prev=0
        for _ in range(L): arcs.append((prev,nxt)); prev=nxt; nxt+=1
        arcs.append((prev,0))
    return n,arcs
def rho(n,arcs,al):
    M=mp.zeros(n,n); d=[0]*n
    for i,j in arcs: d[i]+=1
    for i,j in arcs: M[i,j]+=(1-al)
    for i in range(n): M[i,i]+=al*d[i]
    ev=mp.eig(M,left=False,right=False)
    return max(mp.re(e) for e in ev)
bad=0
for n in range(5,int(sys.argv[1])+1):
    fams={}
    for a in range(n):
        for b in range(a,n):
            c=n-2-a-b
            if c<0 or (a==0 and b==0): continue
            fams[f"theta({a},{b},{c})"]=theta(a,b,c)
    for k in range(1,n):
        l=n-1-k
        if l>=k: fams[f"inf({k},{l})"]=infty(k,l)
    for al in [mp.mpf('0.95'),mp.mpf('0.98'),mp.mpf('0.99'),mp.mpf('0.995'),mp.mpf('0.999'),mp.mpf('0.9999')]:
        r=sorted((rho(*A,al),nm) for nm,A in fams.items())
        want=[f"theta(0,1,{n-3})",f"theta(1,1,{n-4})",f"theta(0,2,{n-4})"]
        got=[x[1] for x in r[:3]]
        gaps=[r[i+1][0]-r[i][0] for i in range(3)]
        if got!=want or min(gaps)<=0: bad+=1; print("MISMATCH n",n,"alpha",al,got)
    print("n",n,"ok so far, smallest gap at alpha=0.9999:",mp.nstr(min(gaps),5),flush=True)
print("mismatches",bad)
