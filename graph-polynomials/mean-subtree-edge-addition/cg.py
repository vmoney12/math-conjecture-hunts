import subprocess
class CG:
    def __init__(s): s.names=[]; s.m=[]; s.E=set()
    def c(s,name,size=1): s.names.append(name); s.m.append(size); return s
    def e(s,a,b): i,j=s.names.index(a),s.names.index(b); s.E.add((min(i,j),max(i,j))); return s
    def line(s): return f"{len(s.m)} {' '.join(map(str,s.m))} {len(s.E)} {' '.join(f'{a} {b}' for a,b in sorted(s.E))}"
def run(graphs,verbose=False):
    inp="\n".join(g.line() for g in graphs)+"\n"
    out=subprocess.run(["./msub"]+(["v"] if verbose else []),input=inp,capture_output=True,text=True).stdout
    return out
def end(g,tag,a,j,extra=None):
    # clique of size a: class tag+'R' (a-j twins), tag+'J' (j twins adjacent to path start tag+'p1')
    if a-j>0: g.c(tag+'R',a-j)
    g.c(tag+'J',j)
    if a-j>0: g.e(tag+'R',tag+'J')
    return g
