import random, sys, math
from collections import Counter
def decrypt(ct, key):
    # key: list, key[j] = order in which column j was read (column j is read key[j]-th)
    n=len(ct); w=len(key); R=-(-n//w); full=n%w or w
    lens=[R if j<full else R-1 for j in range(w)]
    order=sorted(range(w), key=lambda j:key[j])
    cols=[None]*w; p=0
    for j in order:
        cols[j]=ct[p:p+lens[j]]; p+=lens[j]
    out=[]
    for r in range(R):
        for j in range(w):
            if r<lens[j]: out.append(cols[j][r])
    return out
def encrypt(pt,key):
    w=len(key); cols=[pt[j::w] for j in range(w)]
    order=sorted(range(w), key=lambda j:key[j]); out=[]
    for j in order: out+=cols[j]
    return out
def stat(seq):
    c=Counter(zip(seq,seq[1:]))
    return sum(v*(v-1) for v in c.values())
def climb(ct,w,iters=4000,restarts=6,rng=random):
    best=None
    for r in range(restarts):
        key=list(range(w)); rng.shuffle(key); cur=stat(decrypt(ct,key))
        T=3.0
        for it in range(iters):
            k2=key[:]; 
            if rng.random()<0.5:
                a,b=rng.sample(range(w),2); k2[a],k2[b]=k2[b],k2[a]
            else:
                a,b=sorted(rng.sample(range(w),2)); k2[a:b+1]=k2[a:b+1][::-1]
            s=stat(decrypt(ct,k2))
            if s>=cur or rng.random()<math.exp((s-cur)/T): key,cur=k2,s
            T=max(0.05,T*0.999)
            if best is None or cur>best[0]: best=(cur,key[:])
    return best
if __name__=="__main__":
    mode=sys.argv[1]
    random.seed(7)
    if mode=='cal':
        txt="The officers of the company met in the old hall near the river and agreed that the supplies would be sent north before the winter came, because the roads would soon be closed by snow and the men in the camp had very little food left for the journey home"
        t=[ord(c)-65 for c in txt.upper() if c.isalpha()][:196]
        for w in (7,11,14):
            key=list(range(w)); random.shuffle(key)
            ct=encrypt(t,key); assert decrypt(ct,key)==t
            print('w',w,'true stat',stat(t),'scrambled',stat(ct))
            for w2 in range(5,16):
                b=climb(ct,w2,iters=3000,restarts=4)
                print('  try',w2,b[0], 'ok' if (w2==w and decrypt(ct,b[1])==t) else '')
    else:
        ct=list(map(int,open('ct_syms.txt').read().split()))
        print('raw stat',stat(ct))
        # null baseline: shuffles
        base=[]
        for i in range(5):
            c2=ct[:]; random.shuffle(c2); base.append(stat(c2))
        print('shuffle stats',base)
        res=[]
        for w in range(2,25):
            b=climb(ct,w,iters=3000,restarts=5)
            res.append((b[0],w,b[1])); print(w,b[0],b[1],flush=True)
        import json; json.dump(res,open('colres.json','w'))
