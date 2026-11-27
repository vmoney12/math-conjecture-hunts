# Starlike tree with one centre and legs L1..L4 (edges). Transmission at distance k on leg L: T0 + k^2 + k(n-2L-1).
import sys
def trans_list(legs):
    n=1+sum(legs); T0=sum(L*(L+1)//2 for L in legs)
    out=[T0]
    for L in legs:
        for k in range(1,L+1): out.append(T0+k*k+k*(n-2*L-1))
    return out
def brute(legs):
    # BFS-free check via explicit distances
    import itertools
    verts=[(None,0)]+[(i,k) for i,L in enumerate(legs) for k in range(1,L+1)]
    def d(x,y):
        if x[0]==y[0] or x[0] is None or y[0] is None:
            if x[0]==y[0]: return abs(x[1]-y[1])
            return x[1]+y[1]
        return x[1]+y[1]
    return [sum(d(x,y) for y in verts) for x in verts]
def is_ti(legs):
    t=trans_list(legs); return len(set(t))==len(t)
if __name__=='__main__':
    for t in range(4):
        legs=[7+33*t,6+33*t,3,1]
        a=sorted(trans_list(legs)); b=sorted(brute(legs)); assert a==b
    print('formula matches brute force for t<=3')
    T=int(sys.argv[1]); bad=[]
    for t in range(T+1):
        if not is_ti([7+33*t,6+33*t,3,1]): bad.append(t)
    print('t up to',T,'non-TI t:',bad[:20],len(bad))
