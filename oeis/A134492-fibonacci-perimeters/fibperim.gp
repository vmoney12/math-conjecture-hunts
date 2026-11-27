isperim(P)={my(N,D);if(P%2,return(0));N=P/2;D=divisors(N);
  for(i=1,#D,my(m=D[i]);if(m<2,next);for(j=i+1,#D,my(q=D[j]);if(q>=2*m,break);if(q%2==1&&gcd(m,q)==1&&(N%(m*q))==0,return([m,q-m,N/(m*q)]))));0}
for(k=1,120,my(F=fibonacci(k),r);r=isperim(F);if(r!=0,if(k%6==0,print(k," F(6n) ",r),print(k," NOT-6n ",r))))
