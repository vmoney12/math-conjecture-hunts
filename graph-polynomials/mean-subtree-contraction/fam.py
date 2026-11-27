from ccon import *
import sys
def barbell(a,b,l):
    m=[a-1,1]+[1]*l+[1,b-1]
    E={(0,1)}|{(i,i+1) for i in range(1,l+2)}|{(l+2,l+3)}
    return m,E
def lolli(a,l):
    m=[a-1,1]+[1]*l; E={(0,1)}|{(i,i+1) for i in range(1,l+1)}; return m,E
fams=[]
for a in (3,4,5,6,8,10):
    for l in (1,2,4,8,12):
        fams.append((f"lollipop a={a} l={l}",lolli(a,l)))
        fams.append((f"barbell a=b={a} l={l}",barbell(a,a,l)))
worst_c=(9,None); worst_d=(-9,None)
for name,(m,E) in fams:
    cs=contractions(m,E); ds=deletions(m,E)
    vals=mus([(m,E)]+[g for _,g in cs]+[g for _,g in ds])
    m0=vals[0]; cv=vals[1:1+len(cs)]; dv=vals[1+len(cs):]
    mindrop=min(m0-x for x in cv); i=min(range(len(cs)),key=lambda i:m0-cv[i])
    mindel=min(dv)-m0 if dv else None
    print(f"{name:28s} mu {m0:.5f} min contraction drop {mindrop:.5f} ({cs[i][0]}) | deletions {len(dv)} min change {mindel}")
