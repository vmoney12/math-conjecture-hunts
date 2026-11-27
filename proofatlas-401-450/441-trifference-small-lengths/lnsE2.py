# Exact neighbourhood check: repeatedly fix F subset of cur, prove or refute an improvement with ./exact
import sys, random, subprocess, time
sys.path.insert(0,'.')
from verify import check
n=int(sys.argv[1]); cur=[l.strip() for l in open(sys.argv[2]) if l.strip()]; rounds=int(sys.argv[3]); seed=int(sys.argv[4]); limit=sys.argv[5]
random.seed(seed); tag=f'{n}_{seed}'; frac=0.6; stats={'none':0,'limit':0,'toobig':0,'found':0}; maxfree=0; moves=0
for r in range(rounds):
    u=random.random()
    if u<0.3:
        j=random.randrange(n); s=random.choice("012"); F=[w for w in cur if w[j]!=s]; F=random.sample(F,max(3,int(len(F)*min(1,frac+0.2))))
    else: F=random.sample(cur,max(3,int(frac*len(cur))))
    open(f'exF_{tag}.txt','w').write("\n".join(F)+"\n")
    pool=subprocess.run(['./nbhdt',str(n),f'exF_{tag}.txt'],capture_output=True,text=True).stdout.split()
    if len(pool)>4096: stats['toobig']+=1; frac=min(0.95,frac+0.02); continue
    lb=len(cur)-len(F); t=time.time()
    out=subprocess.run(['./exact2',f'exF_{tag}.txt',str(lb),limit],input="\n".join(pool)+"\n",capture_output=True,text=True).stdout.split("\n")
    st=out[0].split()[1]; stats[st]+=1; dt=time.time()-t
    if st=='none':
        maxfree=max(maxfree,lb)
        if dt<20: frac=max(0.2,frac-0.01)
        if random.random()<0.6:
            res=subprocess.run(['./fixls',str(r+seed*1000),'20000',str(len(cur)-3),f'exF_{tag}.txt'],input="\n".join(pool)+"\n",capture_output=True,text=True).stdout.split()
            if res and int(res[1])==len(cur) and check(res[2:])[0] and set(res[2:])!=set(cur): cur=res[2:]; moves+=1
    elif st=='limit': frac=min(0.95,frac+0.02)
    elif st=='found':
        words=[w for w in out[1:] if w.strip()]
        if check(words)[0] and len(words)>len(cur):
            cur=words; open(f'lnsE_best_{tag}.txt','w').write("\n".join(cur)+"\n"); print(f"round {r}: IMPROVED -> {len(cur)}",flush=True)
        else: print("round",r,"found but check failed",len(words),flush=True)
    if r%10==0: print(f"round {r} frac {frac:.2f} |F| {len(F)} pool {len(pool)} {st} {dt:.1f}s stats {stats} largest freed-and-proved {maxfree} plateau moves {moves}",flush=True)
print("final",len(cur),stats,maxfree)
