import numpy as np, ci, glob, os
D='/home/user/data'
def load(pattern):
    fs=sorted(glob.glob(os.path.join(D,pattern)))
    if not fs: return None
    if len(fs)==1: return np.memmap(fs[0],dtype=ci.DT,mode='r')
    return [np.memmap(f,dtype=ci.DT,mode='r') for f in fs]
def report(a, mask, slack, name, keep=5):
    sub=a[mask]; s=slack(sub); i=np.argsort(s)[:keep]
    print(f"{name}: tested {mask.sum()}, viol {(s<-1e-9).sum()}, min slack {s[i[0]]:.6g} at {sub['g6'][i[0]].decode()} (n={int(sub['N'][i[0]])})")
    return sub[i], s[i]

def filt(pattern, fn):
    """load only rows where fn(chunk) is True, chunked over memmaps"""
    x=load(pattern); xs=x if isinstance(x,list) else [x]; out=[]
    for mm in xs:
        for i in range(0,len(mm),2000000):
            c=mm[i:i+2000000]; out.append(np.array(c[fn(c)]))
    return np.concatenate(out)
