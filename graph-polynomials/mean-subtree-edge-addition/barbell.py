import sys
# K_a - path with l internal vertices - K_b
amax,lmax=int(sys.argv[1]),int(sys.argv[2])
for a in range(2,amax+1):
  for b in range(2,a+1):
    for l in range(0,lmax+1):
        m=[a-1,1]+[1]*l+[1,b-1]; k=len(m)
        E=[(0,1)]+[(i,i+1) for i in range(1,l+2)]+[(l+2,l+3)]
        print(k," ".join(map(str,m)),len(E)," ".join(f"{x} {y}" for x,y in E))
