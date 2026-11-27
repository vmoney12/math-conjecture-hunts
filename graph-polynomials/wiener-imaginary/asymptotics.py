"""Large-n behaviour of the top imaginary part, heuristic support only (floating point).
Wiener coefficients are quadratic in the number of leaves, so they are interpolated from three small trees."""
import mpmath as mp
from verify import reduced_wiener, spider, A
mp.mp.dps = 30
def coeffs_at(fam, base, n):
    Ls = [0, 1, 2]; cs = [reduced_wiener(base + L, fam(base + L)) for L in Ls]
    D = max(len(c) for c in cs); cs = [c + [0]*(D - len(c)) for c in cs]
    L = n - base
    return [cs[0][i] + (cs[1][i]-cs[0][i])*L + (cs[2][i]-2*cs[1][i]+cs[0][i])*L*(L-1)//2 for i in range(D)]
for n in [29, 100, 1000, 10**4, 10**5, 10**6]:
    s = coeffs_at(spider, 9, n); a = coeffs_at(A, 12, n)
    ims = max(mp.im(z) for z in mp.polyroots(s[::-1], maxsteps=300, extraprec=300))
    ima = max(mp.im(z) for z in mp.polyroots(a[::-1], maxsteps=300, extraprec=300))
    print(f"n={n}: spider Im/sqrt(n) = {float(ims/mp.sqrt(n)):.5f}   A_n Im/sqrt(n) = {float(ima/mp.sqrt(n)):.5f}")
print("predicted limits: spider sqrt(1+1/sqrt2) =", float(mp.sqrt(1+1/mp.sqrt(2))), "  A_n sqrt(2) =", float(mp.sqrt(2)))
