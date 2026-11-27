# Eccentricity and Seidel spectra of connected cographs (all, n<=NMAX) and C-graphs (m even, n<=NC).
# Open Problems 14.3 (eccentricity interval between -1-sqrt2 and -2) and 14.5 (Seidel interval around (-1,1)).
import sys, itertools, numpy as np
from scipy.sparse.csgraph import shortest_path
import coglib
NMAX=int(sys.argv[1]); NC=int(sys.argv[2])
R=-1-np.sqrt(2); tol=1e-7
def ecc(A):
    D=shortest_path(A,unweighted=True,directed=False); e=D.max(1)
    E=np.where(D==np.minimum.outer(e,e),D,0.0); np.fill_diagonal(E,0); return E
def sei(A):
    n=len(A); return np.ones((n,n))-np.eye(n)-2*A
def cgraph(alpha):
    A=np.zeros((alpha[0],alpha[0]))
    for a in alpha[1:]:
        n0=A.shape[0]; B=np.zeros((n0+a,n0+a)); B[:n0,:n0]=A; B[n0:,n0:]=1-np.eye(a)
        A=1-B-np.eye(n0+a)
    return A
def comps(n):
    for cuts in itertools.product([0,1],repeat=n-1):
        a=[];c=1
        for b in cuts:
            if b: a.append(c); c=1
            else: c+=1
        a.append(c); yield tuple(a)
class Rec:
    def __init__(s): s.v={}
    def up(s,key,val,lab,better):
        if key not in s.v or better(val,s.v[key][0]): s.v[key]=(val,lab)
def scan(graphs,tag,n,out):
    r=Rec(); cnt_in_ecc=0; cnt_in_ecc2=0; cnt_in_sei=0
    exE=exS=None
    for lab,A in graphs:
        we=np.linalg.eigvalsh(ecc(A)); ws=np.linalg.eigvalsh(sei(A))
        a=we[(we>R+tol)&(we<-2-tol)]
        if len(a): cnt_in_ecc+=1; exE=exE or (lab,a.tolist())
        b=we[(we>-2+tol)&(we<-tol)]
        if len(b): cnt_in_ecc2+=1
        lo=we[we<=R+tol]
        if len(lo): r.up('ecc_max_le_R',lo.max(),lab,lambda x,y:x>y)
        hi=we[(we>=-2-tol)&(we<-2+tol)]
        bel=we[we< -2-tol]
        if len(bel): r.up('ecc_max_below_-2',bel.max(),lab,lambda x,y:x>y)
        c=ws[(ws>-1+tol)&(ws<1-tol)]
        if len(c): cnt_in_sei+=1; exS=exS or (lab,c.tolist())
        sb=ws[ws< -1-tol]; sa=ws[ws>1+tol]
        if len(sb): r.up('sei_max_below_-1',sb.max(),lab,lambda x,y:x>y)
        if len(sa): r.up('sei_min_above_1',sa.min(),lab,lambda x,y:x<y)
    print(f"{tag} n={n} graphs={len(graphs)} ecc_in(-1-√2,-2)={cnt_in_ecc} ecc_in(-2,0)={cnt_in_ecc2} sei_in(-1,1)={cnt_in_sei}",flush=True)
    for k,(val,lab) in sorted(r.v.items()): print(f"   {k}={val:.9f} at {lab}",flush=True)
    if exE: print("   ecc example:",exE,flush=True)
    if exS: print("   sei example:",exS,flush=True)
coglib.build(NMAX)
for n in range(3,NMAX+1):
    scan([(coglib.name(g),coglib.adj(g)) for g in coglib.conn[n]],'COGRAPH',n,None)
for n in range(3,NC+1):
    gl=[]
    for al in comps(n):
        if len(al)%2==0: gl.append((str(al),cgraph(al)))
    scan(gl,'CGRAPH',n,None)
