import sys
from math import sqrt
def eu(x,y): return sqrt(x*x+y*y+x*y)
def claim(n,D):
    if D==2: return (n-3)*eu(n-1,1)+2*eu(n-1,2)+eu(2,2)   # 2*sqrt3 + ... as printed: + 2*sqrt(3)? see note
    if D==3: return (n-4)*eu(n-2,1)+eu(n-2,3)+eu(n-2,2)+sqrt(13)+sqrt(19)
    if 4<=D<=n-2:
        a=n-D+1
        base=(n-D-1)*eu(a,1)+2*eu(a,2)
        R1= 2*sqrt(19)+sqrt(13) if D==4 else 2*(D-5)*sqrt(3)+3*sqrt(19)+sqrt(7)
        return base+R1
    return None
bad=0
for f in sys.argv[1:]:
  for line in open(f):
    t=line.split(); n=int(t[0][2:]); D=int(t[1][2:]); mx=float(t[4]); c=t[5]; g=t[6]
    cl=claim(n,D)
    if cl is None: print(line.strip()[:60],"(no claim)"); continue
    st="equal" if abs(mx-cl)<1e-8 else ("BEATEN" if mx>cl else "claim not attained")
    if st!="equal" or c!="x1": bad+=1
    print(n,D,"max %.6f"%mx,c,"claim %.6f"%cl,st,g)
print("non-matching rows",bad)
