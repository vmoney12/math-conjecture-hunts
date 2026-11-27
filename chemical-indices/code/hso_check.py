import load, numpy as np
res=[]
for n in range(4,11):
    a=load.load(f'conn{n}.bin') if n<10 else load.load('conn10_*.bin')
    for m in range(n, n*(n-1)//2+1):
        b=a[a['M']==m]
        if len(b)==0: continue
        l=m-n+1
        for idx,ext,part in [('CDSO','min','a'),('HSO','max','a'),('CDSO','max','b'),('HSO','min','b')]:
            v=b[idx]; t= v.min() if ext=='min' else v.max()
            opt=b[np.abs(v-t)<1e-9]
            if part=='a':
                ok=(opt['MAXD']==n-1); 
                if not ok.all():
                    # runner-up with dominating vertex
                    dv=b[b['MAXD']==n-1][idx]
                    best_dom = (dv.min() if ext=='min' else dv.max()) if len(dv) else None
                    res.append((n,m,l,idx,ext,'(a) dominating vertex',len(opt),int(ok.sum()),float(t),best_dom,opt['g6'][0].decode()))
            else:
                if l<2 or m>3*n/2: continue
                ok=np.isin(opt['MIND'],[2,3])&np.isin(opt['MAXD'],[2,3])
                if not ok.all():
                    w=b[np.isin(b['MIND'],[2,3])&np.isin(b['MAXD'],[2,3])][idx]
                    best23=(w.min() if ext=='min' else w.max()) if len(w) else None
                    res.append((n,m,l,idx,ext,'(b) degrees in {2,3}',len(opt),int(ok.sum()),float(t),best23,opt['g6'][0].decode()))
for r in res: print(r)
print(len(res))
