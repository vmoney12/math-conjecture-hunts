import ctypes, numpy as np, os
_lib=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libwl.so'))
_lib.wl.restype=ctypes.c_longlong
_lib.wl.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p]
def WLc(n,edges):
    e=np.array(edges,dtype=np.int32).reshape(-1,2); eu=np.ascontiguousarray(e[:,0]); ev=np.ascontiguousarray(e[:,1])
    return _lib.wl(n,len(e),eu.ctypes.data,ev.ctypes.data)
def dumbbell_edges(a,b,l):
    # vertices: K_a = 0..a-1 (u=0), path internal a..a+l-2, K_b = a+l-1 .. (v = a+l-1)
    E=[(i,j) for i in range(a) for j in range(i+1,a)]
    s=a+l-1; E+=[(s+i,s+j) for i in range(b) for j in range(i+1,b)]
    path=[0]+list(range(a,a+l-1))+[s]
    E+=[(path[i],path[i+1]) for i in range(l)]
    return a+b+l-1,E,path
