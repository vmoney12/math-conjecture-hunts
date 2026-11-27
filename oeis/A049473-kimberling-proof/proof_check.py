# Symbolic checks for the A049473 proof (Kimberling's conjecture: s(a(n)) < 1/n^2 < s(a(n)-1)).
import sympy as sp
k,h,m,e = sp.symbols('k h m e', positive=True)
c = sp.Rational(1,24)
g  = lambda x: 1/(2*x**2) - 1/(8*x**4) + c/x**6
g0 = lambda x: 1/(2*x**2)
def pos_for_large(expr, var, start):
    """True if rational expr > 0 for all real var >= start: numerator/denominator sign and real roots."""
    num, den = sp.fraction(sp.together(sp.simplify(expr)))
    num = sp.Poly(sp.expand(num), var); den = sp.Poly(sp.expand(den), var)
    rr = [r for r in sp.real_roots(num) if r >= start] + [r for r in sp.real_roots(den) if r >= start]
    t = sp.Rational(start) + 1
    val = sp.Rational(num.eval(t)) / sp.Rational(den.eval(t))
    return (len(rr) == 0 and val > 0), [sp.N(r, 8) for r in sp.real_roots(num)]
# 1) upper bound: Delta g0(k) > k^-3 for k >= 1
print("1) g0(k-1/2)-g0(k+1/2)-k^-3 > 0 for k>=1:", pos_for_large(g0(k-sp.Rational(1,2)) - g0(k+sp.Rational(1,2)) - k**-3, k, 1))
# 2) lower bound: k^-3 - Delta g(k) > 0 for k >= 2
ok, roots = pos_for_large(k**-3 - (g(k-sp.Rational(1,2)) - g(k+sp.Rational(1,2))), k, 2)
print("2) k^-3 - [g(k-1/2)-g(k+1/2)] > 0 for k>=2:", ok, " real roots of numerator:", roots)
print("   series:", sp.series(k**-3 - (g(k-sp.Rational(1,2)) - g(k+sp.Rational(1,2))), k, sp.oo, 10))
# 3) Pell case: h = m/2, n^2 = (m^2+1)/2 : need g(m/2) > 2/(m^2+1)
ok, roots = pos_for_large(g(m/2) - 2/(m**2+1), m, 3)
print("3) g(m/2) - 2/(m^2+1) > 0 for m>=3:", ok, roots, " series:", sp.series(g(m/2) - 2/(m**2+1), m, sp.oo, 10))
# 4) j>=7 case: eps >= 7/(8h+4): need g(h) > 1/(2(h+eps)^2) at eps = 7/(8h+4)
ok, roots = pos_for_large(g(h) - 1/(2*(h + 7/(8*h+4))**2), h, sp.Rational(3,2))
print("4) g(h) - 1/(2(h+7/(8h+4))^2) > 0 for h>=3/2:", ok, roots)
