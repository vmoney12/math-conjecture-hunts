import subprocess, sys
from fractions import Fraction as F
from base import c, L
K0,K1=int(sys.argv[1]),int(sys.argv[2])
for k in range(K0,K1+1):
    ck=c(k); n=2
    while n*(n-1)//2 < n+k-1: n+=1
    while F(n,2) < 1+ck+1:
        m=n+k-1; B=1-F(1,n-1)+ck
        if L(n,m)<=B:
            thr=n-B          # C<B  <=>  sum 1/d > n-B
            g=subprocess.Popen(['nauty-geng','-cq','-d2',str(n),f'{m}:{m}'],stdout=subprocess.PIPE)
            out=subprocess.run(['./cfilt',str(thr.numerator),str(thr.denominator)],stdin=g.stdout,capture_output=True,text=True).stdout
            g.wait()
            print(k,n,m,out.strip().replace('\n',' | '),flush=True)
        n+=1
