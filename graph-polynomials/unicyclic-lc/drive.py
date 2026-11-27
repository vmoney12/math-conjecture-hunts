import subprocess, threading, time, os, sys
N=int(sys.argv[1]); MOD=int(sys.argv[2]); OUT=sys.argv[3]
os.makedirs(OUT,exist_ok=True)
donef=os.path.join(OUT,'done.txt')
done=set()
if os.path.exists(donef):
    done={int(l.split()[0]) for l in open(donef) if l.strip()}
todo=[c for c in range(MOD) if c not in done]
lock=threading.Lock(); t0=time.time()
START_LIMIT=float(sys.argv[4]) if len(sys.argv)>4 else 380; HARD=575
def worker():
    while True:
        with lock:
            if not todo or time.time()-t0>START_LIMIT: return
            c=todo.pop(0)
        left=HARD-(time.time()-t0)
        cmd=f"set -o pipefail; timeout {int(left)} nauty-geng -cq {N} {N}:{N} {c}/{MOD} | nice ./ulc | grep -E '^(NONLC|NONUNI|total)' > {OUT}/c{c}.txt"
        r=subprocess.run(['bash','-c',cmd])
        if r.returncode==0:
            last=open(f'{OUT}/c{c}.txt').read().strip().splitlines()[-1]
            with lock:
                with open(donef,'a') as f: f.write(f'{c} {last}\n')
th=[threading.Thread(target=worker) for _ in range(3)]
[t.start() for t in th]; [t.join() for t in th]
done={int(l.split()[0]) for l in open(donef)}
tot=sum(int(l.split()[2]) for l in open(donef)); nl=sum(int(l.split()[4]) for l in open(donef))
print(f'done {len(done)}/{MOD} graphs {tot} nonLC {nl} elapsed {time.time()-t0:.0f}s')
