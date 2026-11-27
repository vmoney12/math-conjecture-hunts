# Large-neighbourhood search: repeatedly fix a random fraction of the current best code,
# collect all words compatible with the fixed part, and re-optimise with fixls.
import sys, random, subprocess, os
sys.path.insert(0,'.')
from verify import check
n=int(sys.argv[1]); best=[l.strip() for l in open(sys.argv[2]) if l.strip()]; rounds=int(sys.argv[3]); seed=int(sys.argv[4])
lo,hi=float(sys.argv[5]),float(sys.argv[6]); iters=sys.argv[7] if len(sys.argv)>7 else '20000'
maxpool=int(sys.argv[8]) if len(sys.argv)>8 else 200000
out=f'lns_best_{n}_{seed}.txt'
random.seed(seed); tag=f'{n}_{seed}'
for r in range(rounds):
    frac=random.uniform(lo,hi); F=random.sample(best,max(3,int(frac*len(best))))
    open(f'lnsF_{tag}.txt','w').write("\n".join(F)+"\n")
    pool=subprocess.run([os.environ.get('NBHD','./nbhd'),str(n),f'lnsF_{tag}.txt'],capture_output=True,text=True).stdout.split()
    if len(pool)>maxpool: continue
    res=subprocess.run(['./fixls',str(r+seed*1000),iters,str(max(len(F)+1,len(best)-8)),f'lnsF_{tag}.txt'],input="\n".join(pool)+"\n",capture_output=True,text=True).stdout.split()
    if not res: continue
    b=int(res[1]); words=res[2:]
    if b>=len(best) and check(words)[0]:
        if b>len(best): print(f"round {r} frac {frac:.2f} pool {len(pool)}: improved {len(best)} -> {b}",flush=True)
        best=words; open(out,'w').write("\n".join(best)+"\n")
    if r%20==0: print(f"round {r} size {len(best)} last pool {len(pool)} got {b}",flush=True)
print("final",len(best))
