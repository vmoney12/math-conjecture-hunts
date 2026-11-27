# For every violation in the exhaustive m<=5 single-star search, compare alpha with Thm 2.9 threshold d/(d+t) (n1=1 in G).
import numpy as np, subprocess
def rho(A, extra, al):
    d=A.sum(1)+extra; M=al*np.diag(d)+(1-al)*A
    return max(abs(np.linalg.eigvals(M)))
def strong(A):
    m=len(A); R=((np.eye(m,dtype=int)+A)>0).astype(int)
    for _ in range(m): R=((R@R)>0).astype(int)
    return R.all()
def parse_d6(s):
    s=s.strip()[1:]; n=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        v=ord(ch)-63; bits+=[(v>>(5-i))&1 for i in range(6)]
    return np.array(bits[:n*n]).reshape(n,n)
worst=0; nviol=0; ngraphs=set(); tot=0
for m in (3,4,5):
    for line in subprocess.run(f"nauty-geng -cq {m} | nauty-directg -q",shell=True,capture_output=True,text=True).stdout.split():
        A=parse_d6(line)
        if not strong(A): continue
        tot+=1
        od=A.sum(1); mx=od.max(); V1=[i for i in range(m) if od[i]==mx]
        for t in (1,2,3,4):
            thr=mx/(mx+t)
            for al in np.arange(0.01,1.0,0.01):
                r1=max(rho(A,np.eye(m)[v]*t,al) for v in V1)
                for w in range(m):
                    if rho(A,np.eye(m)[w]*t,al)>r1+1e-9:
                        nviol+=1; ngraphs.add((m,line)); worst=max(worst,al/thr)
print("strong digraphs",tot,"violating (alpha,t,w) triples",nviol,"distinct G* with a violation",len(ngraphs))
print("max alpha/threshold over violations",worst)
