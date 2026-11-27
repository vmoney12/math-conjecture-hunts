import sys
C=[[int(c) for c in l.strip()] for l in open(sys.argv[1]) if l.strip()]
b=C[0]; M=[[(x-y)%3 for x,y in zip(w,b)] for w in C[1:]]
r=0; n=len(b); M=[row[:] for row in M]
for col in range(n):
    p=next((i for i in range(r,len(M)) if M[i][col]),None)
    if p is None: continue
    M[r],M[p]=M[p],M[r]; inv=M[r][col]  # 1 or 2, self-inverse mod 3
    M[r]=[(x*inv)%3 for x in M[r]]
    for i in range(len(M)):
        if i!=r and M[i][col]:
            f=M[i][col]; M[i]=[(x-f*y)%3 for x,y in zip(M[i],M[r])]
    r+=1
print(sys.argv[1], len(C), "affine rank", r)
