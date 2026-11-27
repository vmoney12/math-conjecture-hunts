import sys
def parse(fn):
    L=[l for l in open(fn).read().strip().split('\n') if l.strip() and not l.startswith(('real','user','sys'))]
    summ={}; per={}
    for l in L[1:9]:
        p=l.split(); summ[p[0]]=(float(p[1]),p[2:])
    for l in L[9:]:
        p=l.split(); m=int(p[0][2:]); per[m]=(int(p[1][6:]),float(p[2][6:]),p[3:])
    return L[0],summ,per
def comb(a,b,ismax):
    if abs(a[0]-b[0])<1e-9: return (a[0],a[1]+b[1])
    return a if ((a[0]>b[0])==ismax) else b
h,s0,p0=parse(sys.argv[1]); _,s1,p1=parse(sys.argv[2])
print(h)
for k in s0:
    r=comb(s0[k],s1[k],'max' in k); print(k,'%.10f'%r[0],' '.join(r[1]))
for m in sorted(set(p0)|set(p1)):
    a=p0.get(m); b=p1.get(m)
    if a and b:
        c=a[0]+b[0]; v,gs=comb((a[1],a[2]),(b[1],b[2]),True)
    else:
        x=a or b; c,v,gs=x[0],x[1],x[2]
    print('m=%d count=%d maxd1=%.10f %s'%(m,c,v,' '.join(gs)))
