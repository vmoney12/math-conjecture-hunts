import numpy as np
def Sa(n,k,a,al):
    b=n-k-a
    ev=[(n-2,k-1),(a+k-2,a-1),(b+k-2,b-1)]
    M=np.array([[n-1+k-1,a,b],[k,a+k-1+a-1,0],[k,0,b+k-1+b-1]],float)
    e=np.linalg.eigvals(M).real
    s=sum(m*(v**al) for v,m in ev if m>0 and v>1e-12)+sum(x**al for x in e if x>1e-12)
    return s
viol=[]
for n in range(4,301):
  for k in range(1,n-2):
    for al in (0.1,0.3,0.5,0.7,0.9,-0.1,-0.3,-0.5,-0.7,-0.9,-1.0):
      base=Sa(n,k,1,al)
      for a in range(2,(n-k)//2+1):
        s=Sa(n,k,a,al)
        if (al>0 and s>base*(1+1e-12)) or (al<0 and s<base*(1-1e-12)):
          viol.append((n,k,a,al,s-base)); break
print(len(viol)); print(viol[:20])
