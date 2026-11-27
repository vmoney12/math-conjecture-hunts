import sys, time
from lib import mat
for n in list(range(31,81))+[100,120,150]:
    t=time.time(); M,B=mat(n); cp=M.charpoly(); N=2*n-3
    c=[int(cp[i]) for i in range(N+1)]; ab=[abs(x) for x in c[:N]]
    m=max(ab); pk=ab.index(m)
    uni=all(ab[i]<=ab[i+1] for i in range(pk)) and all(ab[i]>=ab[i+1] for i in range(pk,N-1))
    c30=c[N-2]==-(n-1)*(n-2)*(2*n*n+6*n-15)//6
    print(n,"peak",pk,"peak-n",pk-n,"peak/n %.4f"%(pk/n),"7n/5 bound",(7*n)//5,"conj30",c30,"unimodal",uni,"%.1fs"%(time.time()-t),flush=True)
