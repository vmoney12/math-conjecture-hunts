# Gadget facts for the f(7) argument, by brute force on Garcia's H15.
# Needed: no internal cycle of length 4, 8, 16, 32, 64 or 128; every simple path between
# attachments z and uA/uB has length >= 3, and between uA and uB has length >= 5.
H7 = ['va','ab','bw','cv','wd','ac','cu','ud','db']
names = [s+'A' for s in 'vabwcdu'] + [s+'B' for s in 'vabwcdu'] + ['z']
gid = {nm: i for i, nm in enumerate(names)}
E15 = [(gid[e[0]+s], gid[e[1]+s]) for s in 'AB' for e in H7] + [(gid['vA'], gid['vB']), (gid['wA'], gid['z']), (gid['z'], gid['wB'])]
adj = [[] for _ in range(15)]
for a, b in E15: adj[a].append(b); adj[b].append(a)
deg = [len(x) for x in adj]
assert sorted(names[i] for i in range(15) if deg[i] == 2) == ['uA', 'uB', 'z'] and all(d in (2, 3) for d in deg)
cyc = set()
def dc(s, v, vis, L):
    for w in adj[v]:
        if w == s and L >= 3: cyc.add(L)
        elif w > s and w not in vis: vis.add(w); dc(s, w, vis, L+1); vis.remove(w)
for s in range(15): dc(s, s, {s}, 1)
def paths(a, b):
    out = set()
    def go(v, vis, L):
        if v == b: out.add(L); return
        for w in adj[v]:
            if w not in vis: vis.add(w); go(w, vis, L+1); vis.remove(w)
    go(a, {a}, 0); return out
pz = paths(gid['z'], gid['uA']) | paths(gid['z'], gid['uB']); pu = paths(gid['uA'], gid['uB'])
print('internal cycle lengths', sorted(cyc)); print('z-u path lengths', sorted(pz)); print('uA-uB path lengths', sorted(pu))
assert not (cyc & {4, 8, 16, 32, 64, 128}) and min(pz) == 3 and min(pu) == 5 and max(pz | pu) <= 14
print('gadget PASS')
