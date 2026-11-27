import numpy as np
NAMES=['m','D','r','pi','rho','avgd','girth','dmin','dmax','alpha','omega','nu','gamma','W','bip']
SPEC=['A','L','Q','Dist','DL','DQ','NL']
def load(n):
    rl=15+7*n
    a=np.fromfile(f'/tmp/claude-0/-home-user/c14d9853-75ce-566d-9e16-2b2b4d0135f4/scratchpad/inv/g{n}.bin',dtype=np.float64).reshape(-1,rl)
    g6=open(f'/tmp/claude-0/-home-user/c14d9853-75ce-566d-9e16-2b2b4d0135f4/scratchpad/inv/g{n}.g6').read().split()
    d={k:a[:,i] for i,k in enumerate(NAMES)}
    for j,s in enumerate(SPEC):
        d[s]=a[:,15+j*n:15+(j+1)*n][:, ::-1]   # descending: d['A'][:,0]=largest
    d['n']=np.full(len(a),n); d['g6']=np.array(g6)
    return d
