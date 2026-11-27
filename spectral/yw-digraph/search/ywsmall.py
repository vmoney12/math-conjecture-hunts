# Exhaustive over strong digraphs on m=3..5 vertices (directg), t=1..4 leaves, alpha grid;
# compare out-star at w vs at v1 (max outdegree of G*, all ties considered: conjecture needs every max vertex? record both).
import numpy as np, sys, subprocess
def rho(A, extra, al):
    d = A.sum(1)+extra
    M = al*np.diag(d)+(1-al)*A
    return max(abs(np.linalg.eigvals(M)))
def strong(A):
    m=len(A); R=((np.eye(m,dtype=int)+A)>0).astype(int)
    for _ in range(m): R=((R@R)>0).astype(int)
    return R.all()
def parse_d6(s):
    # digraph6: '&' then N(n) then bits row-major n*n
    s=s.strip()[1:]
    n=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        v=ord(ch)-63
        bits += [(v>>(5-i))&1 for i in range(6)]
    A=np.array(bits[:n*n]).reshape(n,n)
    return A
best={}
for m in (3,4,5):
    out=subprocess.run(f"nauty-geng -cq {m} | nauty-directg -q",shell=True,capture_output=True,text=True).stdout.split()
    cnt=0
    for line in out:
        A=parse_d6(line)
        if not strong(A): continue
        cnt+=1
        od=A.sum(1); mx=od.max(); V1=[i for i in range(m) if od[i]==mx]
        for t in (1,2,3,4):
            for al in np.arange(0.02,1.0,0.02):
                r1=max(rho(A,np.eye(m)[v]*t,al) for v in V1)   # best over all max-outdegree vertices
                for w in range(m):
                    r=rho(A,np.eye(m)[w]*t,al)
                    if r>r1+1e-9:
                        key=(m,t)
                        g=r-r1
                        if key not in best or g>best[key][0]:
                            best[key]=(g,round(al,2),w,V1,line)
    print("m",m,"strong digraphs",cnt,flush=True)
for k in sorted(best): print(k,best[k])
