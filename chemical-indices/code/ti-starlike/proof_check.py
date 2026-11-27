# Check every cross-leg collision equation for X(7+33t,6+33t,3,1) has no integer solution, via residues.
# f_i(k) = k^2 + alpha_i k; alpha = (3, 5, 11+66t, 15+66t); legs 3 and 4 have k in {1,2,3} and {1}.
import sympy as sp
t=sp.symbols('t',integer=True,nonnegative=True)
alpha=[3,5,11+66*t,15+66*t]
short=[(2,k) for k in (1,2,3)]+[(3,1)]
def f(i,k): return sp.expand(k*k+alpha[i]*k)
QR=lambda m: {(x*x)%m for x in range(m)}
for i in (0,1):
    for (j,k) in short:
        c=f(j,k); disc=sp.expand(alpha[i]**2+4*c)   # k_i integer root of x^2+alpha_i x - c needs disc square
        p=sp.Poly(disc,t); A,B=[int(x) for x in p.all_coeffs()] if p.degree()==1 else (0,int(p.all_coeffs()[0]))
        # disc = A t + B; find modulus m | A (or m with A%m==0) where B is a non-residue
        hit=None
        for m in (3,9,11,8,16,4,5,7):
            if A%m==0 and (B%m) not in QR(m): hit=m; break
        print('leg',i+1,'vs leg',j+1,'k=',k,': disc =',disc,'->', 'no square, mod %d'%hit if hit else 'NOT RULED OUT')
# legs 1 vs 2: (j-k+1)(j+k+4)=4 with j,k>=1 impossible since j+k+4>=6
print('legs 1 vs 2: k^2+3k=j^2+5j  <=> (j-k+1)(j+k+4)=4, impossible for j,k>=1')
# short legs among themselves
for a in short:
    for b in short:
        if a<b: print('short',a,b, sp.simplify(f(*a)-f(*b)))
