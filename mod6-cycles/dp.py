import re, sys
def table(f, extra):
    b = dict(extra)
    for line in open(f):
        m = re.search(r"n=(\d+) b=(\d+)", line)
        if m: b[int(m.group(1))] = int(m.group(2))
    return b
for name, f, extra, lb in [("C34", "exact34.log", {2: 1}, lambda n: 3*((n-2)//2)),
                           ("C04", "exact04.log", {2: 1, 3: 3}, lambda n: 3*((n-1)//2))]:
    b = table(f, extra); N = max(b)
    F = [0]*(N+1); arg = [[] for _ in range(N+1)]
    for n in range(2, N+1):
        F[n] = F[n-1]; arg[n] = arg[n-1][:]
        for a, e in b.items():
            if a <= n and F[n-a+1] + e > F[n]: F[n] = F[n-a+1] + e; arg[n] = arg[n-a+1] + [a]
    print(name, "blocks", sorted(b.items()))
    for n in range(2, N+1):
        print(f"  n={n:2d} ex={F[n]:2d} paper_lb={lb(n):2d} {'BEATS' if F[n] > lb(n) else ''} blocks={arg[n]}")
