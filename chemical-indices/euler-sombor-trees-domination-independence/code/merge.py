import re,sys,glob
pat=re.compile(r'n (\d+) (\S+) (\d+) trees (\d+) min (\S+) cmin (\d+) exmin \[(.*?)\] max (\S+) cmax (\d+) exmax \[(.*?)\]')
def close(a,b): return abs(a-b)<=1e-9*(1+abs(a))
for n in sys.argv[1:]:
  R={}
  for fn in sorted(glob.glob(f'ed_{n}_p*.txt')):
    for line in open(fn):
      m=pat.match(line)
      if not m: continue
      _,typ,k,T,mn,cmn,exn,mx,cmx,exx=m.groups(); key=(typ,int(k)); T=int(T);mn=float(mn);mx=float(mx);cmn=int(cmn);cmx=int(cmx)
      if key not in R: R[key]=[T,mn,cmn,exn,mx,cmx,exx]; continue
      r=R[key]; r[0]+=T
      if close(mn,r[1]): r[2]+=cmn
      elif mn<r[1]: r[1],r[2],r[3]=mn,cmn,exn
      if close(mx,r[4]): r[5]+=cmx
      elif mx>r[4]: r[4],r[5],r[6]=mx,cmx,exx
  order={'EU|gamma':0,'EU|beta':1,'ESO|gamma':2,'ESO2|gamma':3}
  for (typ,k),r in sorted(R.items(),key=lambda x:(order[x[0][0]],x[0][1])):
    print(f'n {n} {typ} {k} trees {r[0]} min {r[1]:.10f} cmin {r[2]} exmin [{r[3]}] max {r[4]:.10f} cmax {r[5]} exmax [{r[6]}]')
