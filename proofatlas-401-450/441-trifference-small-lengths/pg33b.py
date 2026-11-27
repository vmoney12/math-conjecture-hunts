import itertools, random, sys
import numpy as np
pts=[v for v in itertools.product(range(3),repeat=4) if any(v) and v[[i for i in range(4) if v[i]][0]]==1]
idx={p:i for i,p in enumerate(pts)}
def norm(v):
    v=tuple(x%3 for x in v); f=[x for x in v if x][0]; inv=1 if f==1 else 2; return tuple((x*inv)%3 for x in v)
lines=set()
for a,b in itertools.combinations(range(40),2):
    pa,pb=pts[a],pts[b]; L=frozenset([a,b,idx[norm([x+y for x,y in zip(pa,pb)])],idx[norm([x+2*y for x,y in zip(pa,pb)])]]); lines.add(L)
lines=list(lines); assert len(lines)==130
msgs=np.array(list(itertools.product(range(3),repeat=4))); P=np.array(pts); allc=(msgs@P.T)%3
def badcount(cols):
    C=allc[:,cols]; bad=0
    for i in range(81):
        a=C[i]; B=C[i+1:]
        for jj in range(len(B)-1):
            b=B[jj]; Cc=B[jj+1:]; d=((a-b)*(b-Cc)*(Cc-a))%3; bad+=int(np.sum(~np.any(d!=0,axis=1)))
    return bad
def inv(cols):
    S=set(cols); C=allc[1:,cols]; z=np.sum(C==0,axis=1)
    return (tuple(np.bincount(z,minlength=15)), tuple(np.bincount([len(S&L) for L in lines],minlength=5)))
random.seed(int(sys.argv[1])); found={}
for f in ['c14.txt','c14_class1.txt']:
    pass
for trial in range(int(sys.argv[2])):
    cols=random.sample(range(40),14); b=badcount(cols)
    for step in range(400):
        if b==0: break
        i=random.randrange(14); new=random.choice([c for c in range(40) if c not in cols]); c2=cols[:]; c2[i]=new; b2=badcount(c2)
        if b2<=b or random.random()<0.05: cols,b=c2,b2
    if b==0:
        k=inv(cols)
        if k not in found:
            found[k]=cols; print("class",len(found),k,flush=True); C=allc[:,cols]
            open(f'c14_inv{len(found)}_s{sys.argv[1]}.txt','w').write("\n".join(''.join(map(str,r)) for r in C)+"\n")
print("classes",len(found),flush=True)
