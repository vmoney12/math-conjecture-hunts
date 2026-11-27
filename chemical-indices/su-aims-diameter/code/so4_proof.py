# Fourth Sombor f = (pi/2) q(x,y)^2, q = (x^2+y^2)/(x+y). H_n (C4, n-4 pendants at one vertex) minus C*_n, D = n-2.
import sympy as sp
D,E=sp.symbols('D E',positive=True)
q2=lambda x,y: ((sp.S(x)**2+sp.S(y)**2)/(sp.S(x)+y))**2
H=(D-2)*q2(1,D)+2*q2(2,D)+2*q2(2,2)
C=(D-2)*q2(1,D)+q2(2,D)+q2(3,D)+q2(2,3)+q2(1,3)
g=sp.factor(sp.together(H-C)); num,den=sp.fraction(g)
print('(H_n - C*_n)/(pi/2) =',g)
P=sp.Poly(sp.expand(num.subs(D,E+11)),E); print('numerator at D=E+11 (n=E+13) coefficients:',P.all_coeffs())
print('sign of denominator: positive (product of positive factors):',den)
print('values n=12,13,14:',[g.subs(D,k) for k in (10,11,12)],' leading behaviour:',sp.limit(g/D,D,sp.oo),'* D')
