# Second-difference certificate for the index-3 family.
# For a blow-up of an odd cycle (L = 2m+1): T_{h+1} - 2T_h + T_{h-1} = E(h) := 2w_h - w_{h+m} - w_{h+m+1} + s_{h-1} - 2s_h + s_{h+1}.
# Prints, for each t, the h with E(h) != 0, checks E against the directly computed transmissions, and prints the table
# of the levels near the two junctions (h in [L-2, 8] and [m-1, m+9]); every other h only sees the periodic parts.
from fam3 import seq3
TY={"1":(1,0),"K2":(2,1),"2K1":(2,2),"K3":(3,2)}
def data(t):
    s=seq3(t); L=len(s); m=(L-1)//2; w=[TY[x][0] for x in s]; ss=[TY[x][1] for x in s]
    D=lambda a,b: min(abs(a-b),L-abs(a-b))
    T=[sum(w[j]*D(h,j) for j in range(L))+ss[h] for h in range(L)]
    E=[2*w[h]-w[(h+m)%L]-w[(h+m+1)%L]+ss[h-1]-2*ss[h]+ss[(h+1)%L] for h in range(L)]
    d2=[T[(h+1)%L]-2*T[h]+T[h-1] for h in range(L)]
    return s,L,m,w,ss,T,E,d2
bad=0
for t in range(3,41):
    s,L,m,w,ss,T,E,d2=data(t)
    nz={h:E[h] for h in range(L) if E[h]}
    ok = E==d2 and nz=={L-1:1,0:-1,m+7:-1,m+8:1}
    bad+= not ok
    if t<=5 or not ok: print("t",t,"L",L,"m",m,"E nonzero at",nz,"identity holds" if E==d2 else "IDENTITY FAILS","OK" if ok else "FAIL")
print("t = 3..40 checked, failures",bad)
for t in (3,4):
    s,L,m,w,ss,T,E,d2=data(t)
    print("\nt=%d table (h shown relative to 0 or to m)"%t)
    for lab,hs in (("",range(-2,9)),("m",range(m-1,m+10))):
        for h in hs:
            hh=h%L; rel=f"{h}" if lab=="" else f"m{h-m:+d}"
            print(f"{rel:>6} levels h-1,h,h+1 = {s[hh-1]:>3} {s[hh]:>3} {s[(hh+1)%L]:>3} | antipodal h+m,h+m+1 = {s[(hh+m)%L]:>3} {s[(hh+m+1)%L]:>3} | E = {E[hh]:+d}")
