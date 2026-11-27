import re,sys
ref={}
for l in open('ref.txt'):
    a=l.split(); n,m=int(a[0]),int(a[1]); o=float(a[2][2:]); b=float(a[3][2:]); ref[(n,m)]=(o,b)
for f in sys.argv[1:]:
  for l in open(f):
    mm=re.match(r'n=(\d+) m=(\d+) minE=([\d.]+) (.*)',l); n,m,E=int(mm[1]),int(mm[2]),float(mm[3]); ex=mm[4].split()
    o,b=ref[(n,m)]
    import math; thr=n+math.ceil((n-7)/2)  # ceiling, per Ma–Bai
    conj='O' if m<=thr else 'B'
    cv=o if conj=='O' else b
    who=[]
    if abs(E-o)<1e-8: who.append('O')
    if abs(E-b)<1e-8: who.append('B')
    flag='' if abs(E-cv)<1e-8 else '  <-- conj %s=%.6f, min %.6f, gap %.6f, #ex %d'%(conj,cv,E,cv-E,len(ex))
    print(n,m,'thr',thr,'min is',''.join(who) or 'other',flag)
