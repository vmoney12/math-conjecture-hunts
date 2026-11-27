# coefficients for the explicit formula of S(x)=sqrt(x) b(x):
# S(x) ~ -(1+sqrt2)/(-zeta(1/2))... = (1+sqrt2)/zeta(1/2) + 2 Re sum_{gamma>0} A_rho x^{i gamma},  A_rho = -(1+2^(1-rho)) zeta(2 rho)/(zeta'(rho)(rho-1))
import mpmath as mp, sys
mp.mp.dps=20
K=int(sys.argv[1]); out=open(sys.argv[2],'w')
print("const", (1+mp.sqrt(2))/mp.zeta(0.5), file=out)
for k in range(1,K+1):
    r=mp.zetazero(k)
    A=-(1+mp.power(2,1-r))*mp.zeta(2*r)/(mp.zeta(r,derivative=1)*(r-1))
    print(k, mp.nstr(r.imag,18), mp.nstr(A.real,15), mp.nstr(A.imag,15), file=out, flush=True)
