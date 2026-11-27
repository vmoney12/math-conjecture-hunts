# Lower bounds on W for the non-regular candidate classes of a minimum-W chemical graph (max degree 4).
# A minimiser's vertices of degree < 4 are pairwise adjacent (else adding that edge lowers W), which leaves
# five classes besides 4-regular: [2], [33], [31], [22], [332] (degrees of the deficient vertices).
# W = 2*C(n,2) - m + sum over pairs at distance >= 3 of (d - 2).  For a set S of vertices pairwise at
# distance <= 2, every pair at distance >= 3 has at most one end in S, so the excess is at least
# sum_{x in S} ex(x), ex(x) = sum_y (d(x,y)-2)^+ >= Moore-type bound from layer capacities.
def ex_bound(n, layer1, layer2):
    """min of sum_y (d(x,y)-2)^+ when layer sizes are capped: L1 = layer1, L2 <= layer2, L_{k+1} <= 3 L_k."""
    rem = n - 1 - layer1; L2 = min(layer2, rem); rem -= L2; d = 3; cap = 3 * L2; e = 0
    while rem > 0:
        if cap <= 0: return None
        t = min(cap, rem); e += (d - 2) * t; rem -= t; cap = 3 * t; d += 1
    return e
def classes(n):
    out = {}
    # 4-regular Moore bound (all vertices alike, each far pair counted from both ends)
    e4 = ex_bound(n, 4, 12); out['4-regular (Moore bound only)'] = n*(n-1) - 2*n + (n*e4 + 1)//2
    # [2]: v deg 2 with neighbours a, a' (deg 4). S = {v, a, a'}.
    base = n*(n-1) - (2*n - 1)
    out['[2]'] = base + ex_bound(n, 2, 6) + 2*ex_bound(n, 4, 1 + 9)
    # [33]: a, b adjacent, deg 3; x1, x2 the other neighbours of a (deg 4). S = {a, b, x1, x2} (pairwise <= 2).
    out['[33]'] = base + 2*ex_bound(n, 3, 2 + 6) + 2*ex_bound(n, 4, 2 + 9)
    base2 = n*(n-1) - (2*n - 2)
    # [31]: v deg 1 on u deg 3. S = {u, v}.
    out['[31]'] = base2 + ex_bound(n, 1, 2) + ex_bound(n, 3, 0 + 6)
    # [22]: u, v adjacent deg 2. S = {u, v}.
    out['[22]'] = base2 + 2*ex_bound(n, 2, 1 + 3)
    # [332]: w deg 2 on u, v (deg 3, adjacent). S = {u, v, w}.
    out['[332]'] = base2 + ex_bound(n, 2, 1 + 1) + 2*ex_bound(n, 3, 1 + 0 + 3)
    return out
if __name__ == '__main__':
    import sys
    for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        c = classes(n); nr = min(v for k, v in c.items() if k[0] == '[')
        print(n, ' '.join('%s=%d' % (k.split()[0], v) for k, v in c.items()), ' min_nonregular_LB', nr)
