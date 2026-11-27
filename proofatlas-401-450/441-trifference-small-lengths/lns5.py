# LNS with occasional downhill moves; keeps global best in lns_best_<n>_<seed>.txt
import sys, random, subprocess, os
sys.path.insert(0,'.')
from verify import check
n=int(sys.argv[1]); cur=[l.strip() for l in open(sys.argv[2]) if l.strip()]; rounds=int(sys.argv[3]); seed=int(sys.argv[4])
lo,hi=float(sys.argv[5]),float(sys.argv[6]); iters=sys.argv[7]; maxpool=int(sys.argv[8]); pdown=float(sys.argv[9])
NB=os.environ.get('NBHD','./nbhdt'); out=f'lns_best_{n}_{seed}.txt'; best=list(cur)
random.seed(seed); tag=f'{n}_{seed}'
for r in range(rounds):
    frac=random.uniform(lo,hi)
    u=random.random()
    if u<0.35:
        j=random.randrange(n); s=random.choice("012"); F=[w for w in cur if w[j]!=s]
        if len(F)<3: continue
        F=random.sample(F,max(3,int(len(F)*random.uniform(0.7,1.0))))
    elif u<0.7:
        j,k=random.sample(range(n),2); s=random.choice("012"); t=random.choice("012"); F=[w for w in cur if w[j]!=s and w[k]!=t]
        if len(F)<3: continue
    else: F=random.sample(cur,max(3,int(frac*len(cur))))
    open(f'lnsF_{tag}.txt','w').write("\n".join(F)+"\n")
    pool=subprocess.run([NB,str(n),f"lnsF_{tag}.txt",str(maxpool)],capture_output=True,text=True).stdout.split()
    if len(pool)>maxpool: continue
    res=subprocess.run(['./fixls',str(r+seed*1000),iters,str(max(len(F)+1,len(cur)-8)),f'lnsF_{tag}.txt'],input="\n".join(pool)+"\n",capture_output=True,text=True).stdout.split()
    if not res: continue
    b=int(res[1]); words=res[2:]
    if b>=len(cur) or (b==len(cur)-1 and random.random()<pdown):
        if check(words)[0]:
            cur=words
            if len(cur)>len(best):
                best=list(cur); open(out,'w').write("\n".join(best)+"\n"); print(f"round {r}: improved best -> {len(best)}",flush=True)
    if r%20==0: print(f"round {r} cur {len(cur)} best {len(best)} pool {len(pool)} got {b}",flush=True)
print("final",len(best))
