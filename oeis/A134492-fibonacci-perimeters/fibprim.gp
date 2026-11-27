\\ primitive perimeter: P = 2*m*(m+n), m>n>=1, gcd(m,n)=1, m-n odd  <=>  P/2 = m*q, m<q<2m, q odd, gcd(m,q)=1
isprim(P)={my(N);if(P%2,return(0));N=P/2;fordiv(N,m,my(q=N/m);if(m>=2&&m<q&&q<2*m&&q%2==1&&gcd(m,q)==1,return([m,q-m])));0}
s6="";sn="";for(k=3,120,my(F=fibonacci(k),r=isprim(F));if(k%6==0,if(r==0,s6=concat(s6,Str(" ",k))),if(r!=0,sn=concat(sn,Str(" ",k)))));
print("F(6n) NOT primitive perimeters, 6n<=120:",s6);print("non-6n F(k) that ARE primitive perimeters:",sn)
