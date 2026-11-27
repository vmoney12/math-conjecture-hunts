import numpy as np, sys
sys.path.insert(0,'.')
exec(open('small.py').read().split('def paley')[0])
def menon(nv):
    N=2**nv; x=np.arange(N); f=np.zeros(N,dtype=int)
    for i in range(nv//2): f^=((x>>(2*i))&1)&((x>>(2*i+1))&1)
    D=np.nonzero(f)[0]; B=np.zeros((N,N))
    for g in range(N): B[D^g,g]=1
    return B
def hadamard_design(m):  # Sylvester Hadamard 2^m -> (2^m -1, 2^{m-1}-1, 2^{m-2}-1) design (rows/cols except first, entries -1 -> 1)
    H=np.array([[1]])
    for _ in range(m): H=np.block([[H,H],[H,-H]])
    return (H[1:,1:]==-1).astype(float)
def latin36():
    # L3(6) srg(36,15,6,6) from the cyclic Latin square of order 6: cells (i,j), adjacent if same row, col or symbol
    A=np.zeros((36,36))
    for a in range(36):
        for b in range(36):
            if a==b: continue
            i,j=divmod(a,6); k,l=divmod(b,6)
            if i==k or j==l or (i+j)%6==(k+l)%6: A[a,b]=1
    return A  # A^2 = 9I + 6J -> symmetric (36,15,6) design with incidence A
designs={'menon64':menon(6),'hadamard63':hadamard_design(6),'hadamard63c':1-hadamard_design(6),'L3(6)':latin36(),'L3(6)+I':latin36()+np.eye(36)}
for name,B in designs.items():
    p=B.shape[0]
    variants={'delete1block':B[:,1:], 'delete3blocks':B[:,3:], 'delete1pt2blk':B[1:,2:], 'pendant':np.hstack([B,np.eye(p)[:,:1]]),
              'pendant+del2blk':np.hstack([B[:,2:],np.eye(p)[:,:1]])}
    for vn,B2 in variants.items():
        if (B2.shape[0]+B2.shape[1])%2==0: continue
        g=spec_from_B(B2); n=len(g); v,h=best_chain(g); bd=bound(n)
        print('%s %s n=%d sigma=%.4f H=%s bound=%.4f margin=%.4f'%(name,vn,n,v,h,bd,v-bd)); sys.stdout.flush()
