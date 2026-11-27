\\ A220272 independent check in PARI: a(n) for n <= 40, and the largest n <= X failing for each (m,r)
a(n,m,r)=sum(x=1,sqrtint(n-1),isprime(m*x*(n-x^2)+r));
page=[0,0,1,1,2,1,2,1,1,3,2,2,2,1,1,3,3,1,3,2,2,3,2,2,3,2,2,3,1,1,4,3,1,2,2,2,5,3,3,3];
print("first 40 match page: ",vector(40,n,a(n,2,-1))==page);
X=60000;
L=[[2,-1],[1,-1],[1,1],[2,1],[3,-1],[3,1],[4,-1],[4,1],[5,-1],[5,1],[6,-1],[6,1]];
for(i=1,#L,m=L[i][1];r=L[i][2];last=0;for(n=1,X,f=0;for(x=1,sqrtint(n-1),if(isprime(m*x*(n-x^2)+r),f=1;break));if(!f,last=n));print("(m,r)=(",m,",",r,"): largest failure n <= ",X," is ",last));
\\ refinement x <= y for (2,-1)
last=0;for(n=3,X,f=0;for(x=1,sqrtint(n-1),if(x>n-x^2,break);if(isprime(2*x*(n-x^2)-1),f=1;break));if(!f,last=n));print("x<=y refinement: largest failure n in [3,",X,"]: ",last);
quit
