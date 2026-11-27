import numpy as np, subprocess, sys, os
FIELDS="N M MIND MAXD PEND DIAM RAD W GIRTH ALPHA OMEGA NU CHI GAMMA TRI M1 M2 F R RM1 H SC GA ABC AZI SO SORED ESO EU SDD ISI IRR SIGMA ID IRRT LPI1 LPI2 R12 NMAXD NMIND HSO CDSO DSO ASO MAXDIFF".split()
K=len(FIELDS)
DT=np.dtype([('g6','S48')]+[(f,'<f8') for f in FIELDS])
FEAT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'feat')
def stream(cmd, fast=False, chunk=200000):
    """cmd: shell command producing graph6 on stdout"""
    if 'gentreeg' in cmd or 'sparse' in cmd: cmd=f"{cmd} 2>/dev/null | nauty-copyg -g -q"
    p=subprocess.Popen(f"{cmd} 2>/dev/null | {FEAT} {'-fast' if fast else '-full'}",shell=True,stdout=subprocess.PIPE)
    rec=DT.itemsize
    while True:
        b=p.stdout.read(rec*chunk)
        if not b: break
        k=len(b)//rec
        yield np.frombuffer(b[:k*rec],dtype=DT)
    p.wait()
def check(cmd, conjs, fast=False, keep=5, verbose=True):
    """conjs: dict name-> (mask_fn or None, slack_fn). slack<0 = violation"""
    best={k:[] for k in conjs}; cnt={k:0 for k in conjs}; viol={k:0 for k in conjs}; total=0
    for a in stream(cmd,fast):
        total+=len(a)
        for k,(mf,sf) in conjs.items():
            mask=np.ones(len(a),bool) if mf is None else mf(a)
            if not mask.any(): continue
            sub=a[mask]; s=sf(sub); cnt[k]+=len(sub); viol[k]+=int((s< -1e-9).sum())
            idx=np.argsort(s)[:keep]
            best[k]=sorted(best[k]+[(float(s[i]),sub['g6'][i].decode()) for i in idx])[:keep]
    if verbose:
        print(f"[{cmd}] graphs={total}")
        for k in conjs: print(f"  {k}: tested={cnt[k]} violations={viol[k]} minslack={best[k][0][0] if best[k] else None:.6g} worst={best[k][:2]}")
    return best,viol,cnt
