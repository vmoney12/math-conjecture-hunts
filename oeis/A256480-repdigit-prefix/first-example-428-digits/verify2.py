# Second code path: build each number as a decimal string (repdigit followed by n), test divisibility by the moduli.
import gmpy2, sys
s = open('n.txt').read().strip()
Q = [3] + [int(x) for x in open('moduli.txt').read().split()]
assert int(s) % 2 and int(s) % 5
MMAX = int(sys.argv[1])
unc = []
for d in range(1, 10):
    for m in range(1, MMAX + 1):
        N = gmpy2.mpz(str(d) * m + s)
        if not any(N % q == 0 and N > q for q in Q):
            unc.append((d, m))
print('checked m = 1 ..', MMAX, 'for d = 1..9; uncovered:', unc)
