import subprocess
NAMES=['Tan','SO1','SO2','SO11','AG','sigma','Alb']
RANGES={0:range(3,13),1:range(3,13),2:range(3,13),3:range(3,9),4:range(9,13),5:range(3,13),6:range(3,13)}
for idx in range(7):
  for D in RANGES[idx]:
    nmax=min(400,20*D+1)
    out=subprocess.run(['./dp',str(D),str(nmax),str(idx),'1,D/2,D'],capture_output=True,text=True).stdout.split('\n')
    issues=[];cnt=0
    for l in out:
        if not l: continue
        p=dict(kv.split('=') for kv in l.split())
        n=int(p['n'])
        if n%D!=1 or n<=D+1: continue
        b=float(p['basis_only']); o=float(p['nonbasis']); cnt+=1
        if o>b+1e-9: issues.append((n,'BEATEN',b,o))
        elif abs(o-b)<=1e-9: issues.append((n,'TIE',b,o))
    print(NAMES[idx],'D=',D,'checked',cnt,'n values; issues:',issues[:4],'...' if len(issues)>4 else '', len(issues))
