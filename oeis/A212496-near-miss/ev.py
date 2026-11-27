import numpy as np, sys
rows=[l.split() for l in open('zeros.txt') if not l.startswith('const')]
c0=float(open('zeros.txt').readline().split()[1])
g=np.array([float(r[1]) for r in rows]); A=np.array([float(r[2])+1j*float(r[3]) for r in rows])
def S(t,K,smooth=True):
    gg=g[:K]; AA=A[:K]
    w=np.ones(K)
    if smooth:
        u=gg/gg[-1]; w=(1-u)*np.cos(np.pi*u)+np.sin(np.pi*u)/np.pi   # standard smoothing kernel
    t=np.atleast_1d(t)
    out=np.empty(len(t))
    for i in range(0,len(t),20000):
        tt=t[i:i+20000]
        out[i:i+20000]=c0+2*np.real(np.exp(1j*np.outer(tt,gg))@(AA*w))
    return out
if __name__=="__main__":
    K=int(sys.argv[1])
    for n in [5890,193624,1226855,17593752,604206190,123579784,3593464,1000000000]:
        print(n, S(np.log(n),K)[0], S(np.log(n),K,False)[0])
