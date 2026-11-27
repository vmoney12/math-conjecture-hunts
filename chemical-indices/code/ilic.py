import numpy as np, sys
sys.path.insert(0,'/home/user/ci'); sys.path.insert(0,'/home/user/ci/dist')
import load as L, dl
for n in range(4,11):
    pc='conn%d.bin'%n if n<10 else 'conn10_*.bin'; pd='dist%d.bin'%n if n<10 else 'dist10_*.bin'
    cs=L.load(pc); cs=cs if isinstance(cs,list) else [cs]; ds=dl.load(pd)
    tot=0; v1=0; best1=(1e9,''); best2=(1e9,''); eq1=0; v2=0
    b1=np.sqrt(n-1)+2-1/n
    b2= n/2 if n<=13 else np.sqrt(n-1)*(2-1/n)
    for c,d in zip(cs,ds):
        assert len(c)==len(d)
        for i in range(0,len(c),3000000):
            cc=c[i:i+3000000]; dd=d[i:i+3000000]
            assert (cc['g6']==dd['g6']).all()
            s1=cc['R']+dd['AVEC']-b1; s2=cc['R']*dd['AVEC']-b2
            tot+=len(cc); v1+=(s1<-1e-9).sum(); eq1+=(np.abs(s1)<1e-9).sum(); v2+=(s2<-1e-9).sum()
            j=np.argmin(s1)
            if s1[j]<best1[0]: best1=(s1[j],cc['g6'][j].decode())
            j=np.argmin(s2)
            if s2[j]<best2[0]: best2=(s2[j],cc['g6'][j].decode())
    print(n,'graphs',tot,'7.1 viol',v1,'eq',eq1,'min',round(best1[0],6),best1[1],'| 7.2 viol',v2,'min',round(best2[0],6),best2[1])
