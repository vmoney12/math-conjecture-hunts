# Symbolic checks for the Wang-Guo Conj 4.1 write-up.
import sympy as sp
q, y, x = sp.symbols('q y x', positive=True)
n = q**2 + q + 1
# quotient of the equitable partition {absolute, external, internal}, q odd
B = sp.Matrix([[0, q, 0], [2, (q-1)/2, (q-1)/2], [0, (q+1)/2, (q+1)/2]])
p = sp.expand((x*sp.eye(3) - B).det())
print("charpoly:", p, "| matches x^3-qx^2-2qx+q^2+q:", sp.simplify(p - (x**3 - q*x**2 - 2*q*x + q**2 + q)) == 0)
# B_3 = y satisfies y^2 = y + (n-3)
c = n - 3
red = sp.rem(sp.expand(p.subs(x, y)), y**2 - y - c, y)
print("p(B3) reduced:", sp.factor(sp.expand(red)))
print("expected (q^2-2q-1) y - (q^3-q^2-4q+2):", sp.expand(red - ((q**2-2*q-1)*y - (q**3-q**2-4*q+2))) == 0)
ratio = sp.apart((q**3-q**2-4*q+2)/(q**2-2*q-1), q)
print("threshold:", ratio)
# need 2/(2q+1) >= (q-3)/(q^2-2q-1)
print("2(q^2-2q-1) - (q-3)(2q+1) =", sp.expand(2*(q**2-2*q-1) - (q-3)*(2*q+1)))
# all-ones bound for s >= 4: eps(2q+1) < 3
eps = (q+1)/n
print("3 - eps(2q+1) =", sp.simplify(3 - eps*(2*q+1)))
