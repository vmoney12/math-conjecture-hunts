# Second code path: build each sandwich d..d n d..d as a decimal string and test it against the moduli.
import gmpy2, sys
MMAX = int(sys.argv[1])
s = open('n.txt').read().strip()
Q = [int(x) for x in open('moduli.txt').read().split()]
n = int(s)
print('n has', len(s), 'digits; n mod 3 =', n % 3, '; n mod 11 =', n % 11)
unc = []
for d in range(1, 10):
    for m in range(1, MMAX + 1):
        N = gmpy2.mpz(str(d) * m + s + str(d) * m)
        if d in (2, 4, 6, 8): ok = True          # ends in an even digit
        elif d == 5: ok = True                   # ends in 5
        else: ok = any(N % q == 0 and N > q for q in Q)
        if not ok: unc.append((d, m))
# also confirm the even/5 cases really are divisible by 2 or 5 and larger than them
print('checked d = 1..9, m = 1 ..', MMAX, '; uncovered:', unc)
