import sys, numpy as np, time
sys.path.insert(0,'/home/user/ci/swinv')
from swdp import values, star
k=int(sys.argv[1]); X=int(sys.argv[2]); r=int(sys.argv[3]); P=int(sys.argv[4]); outf=sys.argv[5]
tot=np.zeros(X+1,dtype=bool); n=k
while star(n,k)<=X:
    if n%P==r:
        t=time.time(); v=values(n,k,X); tot|=v
        print(n,int(v.sum()),round(time.time()-t,1),flush=True)
        np.save(outf,tot)
    n+=1
np.save(outf,tot); print('done',flush=True)
