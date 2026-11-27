import sys, glob
from mpmath import mp, mpf, sqrt
mp.dps=40
K=[(1,1),(1,2),(1,3),(1,4),(2,2),(2,3),(2,4),(3,3),(3,4),(4,4)]
A={
 'A1 recip sum-conn sqrt(x+y)':lambda x,y: sqrt(x+y),
 'A2 Sombor':lambda x,y: sqrt(x*x+y*y),
 'A3 reduced Sombor':lambda x,y: sqrt((x-1)**2+(y-1)**2),
 'A4 Euler Sombor sqrt(x2+y2+xy)':lambda x,y: sqrt(x*x+y*y+x*y),
 'A4b sqrt(x2+y2)+xy':lambda x,y: sqrt(x*x+y*y)+x*y,
 'A5 reduced Euler Sombor':lambda x,y: sqrt((x-1)**2+(y-1)**2+(x-1)*(y-1)),
 'A5b sqrt(a2+b2)+ab':lambda x,y: sqrt((x-1)**2+(y-1)**2)+(x-1)*(y-1),
 'A6 cubic Sombor sqrt(x3+y3)':lambda x,y: sqrt(x**3+y**3),
 'A7 (x2+y2)/sqrt(x+y)':lambda x,y: (x*x+y*y)/sqrt(x+y),
 'A8 sqrt(x2+y2)+x+y':lambda x,y: sqrt(x*x+y*y)+x+y,
 'A8b sqrt(x2+y2+x+y)':lambda x,y: sqrt(x*x+y*y+x+y),
}
B={
 'B1 recip Randic sqrt(xy)':lambda x,y: sqrt(x*y),
 'B2 (x+y-2)^2':lambda x,y: mpf(x+y-2)**2,
 'B3 elliptic Sombor':lambda x,y:(x+y)*sqrt(x*x+y*y),
 'B4 Zagreb-Sombor':lambda x,y: x*y*sqrt(x*x+y*y),
 'B5 (x+y)sqrt(xy)':lambda x,y:(x+y)*sqrt(x*y),
 'B6 (x+y)sqrt(x3+y3)':lambda x,y:(x+y)*sqrt(x**3+y**3),
 'B7 xy sqrt(x3+y3)':lambda x,y: x*y*sqrt(x**3+y**3),
}
def vec(d): return tuple(d.get(k,0) for k in K)
def claimA(n):
    if n%4==0: return {(1,2):(n+4)//4,(2,4):(n+4)//4,(1,4):(n-4)//4,(4,4):(n-8)//4}
    if n==10: return {(1,2):3,(2,4):2,(1,4):1,(1,3):1,(2,3):1,(3,4):1}
    return {(1,2):(n+2)//4,(2,4):(n+2)//4,(1,4):(n-6)//4,(4,4):(n-14)//4,(1,3):1,(3,4):2}
def claimB(n):
    if n%4==0: return claimA(n)
    return {(1,2):(n+2)//4,(2,4):(n-2)//4,(1,4):(n-6)//4,(4,4):(n-10)//4,(1,3):1,(2,3):1,(3,4):1}
if __name__=="__main__":
  for fn in sorted(glob.glob('sig_*.txt'),key=lambda s:int(s[4:-4])):
      n=int(fn[4:-4])
      if n<8: continue
      rows=[]
      for line in open(fn):
          p=line.split();
          if len(p)<11: continue
          rows.append((tuple(map(int,p[:10])),p[10]))
      if not rows: continue
      for tabname,T,cl in (('MATCH97',A,claimA),('ContMath',B,claimB)):
          cv=vec(cl(n)); incl=any(v==cv for v,_ in rows)
          for name,f in T.items():
              F=[f(x,y) for x,y in K]
              vals=sorted(((sum(c*w for c,w in zip(v,F)),v,g) for v,g in rows),reverse=True)
              c=sum(c*w for c,w in zip(cv,F)); top=vals[0][0]; ties=sum(1 for v in vals if abs(v[0]-top)<mpf(10)**-25)
              if abs(top-c)<mpf(10)**-25 and ties==1: st='ok'
              elif abs(top-c)<mpf(10)**-25: st=f'ok value, {ties} vectors tie'
              elif top>c: st='BEATEN'
              else: st='claim above max (claimed vector exists: %s)'%incl
              if st!='ok': print(f"n={n} {tabname} {name}: max={mp.nstr(top,12)} claimed={mp.nstr(c,12)} {st} best={vals[0][1]} {vals[0][2]}")
      print(f"n={n} done, {len(rows)} vectors, claimed A vector present={any(v==vec(claimA(n)) for v,_ in rows)}, B present={any(v==vec(claimB(n)) for v,_ in rows)}")
  