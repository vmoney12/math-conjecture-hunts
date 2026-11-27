import numpy as np, sys
exec(open('small.py').read().split('def paley')[0])
exec(open('small2.py').read().split('designs=')[0].split("exec(open('small.py')")[1].split('\n',1)[1])
def local_chain(g,R=3):
    n=len(g); mid=np.abs(g[2:n-2]).sum(); best=(-1,None)
    c=[round(n/3),round(n/6),round(n/3)]
    for x1 in range(c[0]-R,c[0]+R+1):
     for x2 in range(c[1]-R,c[1]+R+1):
      for y1 in range(c[2]-R,c[2]+R+1):
        y2=n-x1-x2-y1
        if min(x1,x2,y1,y2)<1: continue
        a11=np.sqrt(x1*y1); a12=np.sqrt(x1*y2); a21=np.sqrt(x2*y1)
        T=a11**2+a12**2+a21**2; Dt=(a12*a21)**2
        disc=np.sqrt(max(T*T-4*Dt,0)); l1=np.sqrt((T+disc)/2); l2=np.sqrt(max((T-disc)/2,0))
        s=abs(g[0]-l1)+abs(g[1]-l2)+mid+abs(g[n-2]+l2)+abs(g[n-1]+l1)
        if s>best[0]: best=(s,(x1,x2,y1,y2))
    return best
rng=np.random.default_rng(int(sys.argv[2]))
name=sys.argv[1]
B=menon(6) if name=='menon64' else (1-hadamard_design(6))
rows=list(range(B.shape[0])); cols=list(range(B.shape[1]))
bounds={}
def margin(rs,cs,full=False):
    Bs=B[np.ix_(rs,cs)]; g=spec_from_B(Bs); n=len(g)
    if n not in bounds: bounds[n]=bound(n) if n%2 else None
    v,h=(best_chain(g) if full else local_chain(g))
    return v,h,n
hist=[]
while len(rows)+len(cols)>109:
    cand=[]
    for side in (0,1):
        lst=rows if side==0 else cols
        for idx in rng.permutation(len(lst))[:40]:
            rs=rows[:]; cs=cols[:]
            if side==0: del rs[idx]
            else: del cs[idx]
            v,h,n=margin(rs,cs)
            # score: sigma minus bound for odd; for even n use bound of n-1 shifted? use sigma - bound(n+1) approx: just sigma
            cand.append((v,side,idx))
    v,side,idx=max(cand)
    if side==0: del rows[idx]
    else: del cols[idx]
    n=len(rows)+len(cols)
    if n%2:
        vf,hf,_=margin(rows,cols,full=True)
        print('n=%d rows=%d cols=%d sigma=%.4f H=%s bound=%.4f margin=%.4f'%(n,len(rows),len(cols),vf,hf,bounds[n],vf-bounds[n])); sys.stdout.flush()
        np.save('best_%s_%d.npy'%(name,n),B[np.ix_(rows,cols)])
