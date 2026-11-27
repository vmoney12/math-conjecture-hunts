import sympy,sys
N=int(sys.argv[1])
A=[];k=1
while True:
  p=sympy.primepi(k*(k+1)//2)
  if p>N: break
  A.append(int(p)); k+=1
B=[];m=1
while True:
  p=sympy.primepi(m*m)
  if p>N: break
  B.append(int(p)); m+=1
cnt=[0]*(N+1)
for a in A:
  for b in B:
    if a+b<=N: cnt[a+b]+=1
print(cnt[1:26]); print('ones',[n for n in range(2,N+1) if cnt[n]==1],'zeros',[n for n in range(2,N+1) if cnt[n]==0])
