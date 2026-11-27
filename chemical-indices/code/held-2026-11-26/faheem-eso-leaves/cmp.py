import re,sys
from math import sqrt
s2,s5,s10,s13,s17=sqrt(2),sqrt(5),sqrt(10),sqrt(13),sqrt(17)
def thm1ii(n,l):
    if l==3 and n>=5: return 3*s5+5*s13+8*s10+4*(n-5)*sqrt(8)
    if 4<=l<=(n+5)//3: return 4*l*s10+10*(l-3)*s13+4*(n-3*l+5)*sqrt(8)
def thm4(n,l):
    if l<5 or n<8: return None,None
    if l%2==0:
        if n<=(5*l-2)/2: return 16*(l-4)*s2+5*(5*l-2*n-2)/2*s17+15*(2*n-3*l+2)/2*s5,"even-low"
        return 4*(2*n-5*l+2)*s2+15*l*s5,"even-high(as printed)"
    else:
        if n<=(5*l-7)/2: return 16*(l-5)*s2+15*(2*n-3*l+1)/2*s5+5*(5*l-5-2*n)/2*s17+35+8*s10,"odd-low"
        if (5*l-5)/2<=n<=(5*l-3)/2: return 16*(l-5)*s2+3*(2*n-3*l+1)/2*s5+12*(l-2)*s5+5*(2*n-5*l+5)/2*s13+35+2*(5*l-1-2*n)*s10,"odd-mid"
        if n>=(5*l-1)/2: return 16*(l-5)*s2+3*l*s5+12*(l-2)*s5+10*s13+35+4*(2*n-5*l+1)*s2,"odd-high"
    return None,None
bad1=bad4=0;ok1=ok4=0
for line in open(sys.argv[1]):
    t=line.split(); n=int(t[0][2:]); l=int(t[1][2:])
    emin=float(t[4]); 
    c=thm1ii(n,l)
    if c is not None and n>=3*l-5:
        if abs(c-emin)>1e-6: bad1+=1; print("Thm1(ii)",n,l,"min",emin,"claimed",round(c,10),"x"+t[5][1:],t[6])
        else: ok1+=1
    if 'chemESOmax' in line:
        i=t.index('chemESOmax'); cm=float(t[i+1]); c,case=thm4(n,l)
        if c is not None:
            tag="BEATEN" if cm>c+1e-6 else ("equal" if abs(cm-c)<1e-6 else "claimed-above-max")
            if tag!="equal": bad4+=1; print("Thm4",case,n,l,"max",round(cm,8),"claimed",round(c,8),tag,t[i+2],t[i+3])
            else: ok4+=1
print("Thm1(ii) ok",ok1,"bad",bad1,"| Thm4 ok",ok4,"bad",bad4)
