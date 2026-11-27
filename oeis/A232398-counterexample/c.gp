a(n)=my(c=0,s);for(m=1,64,if(2^m-m>=n,break);for(k=1,m,s=(2^k-k)+(2^m-m);if(s<=n-2&&isprime(n-s),c++)));c
print("first40 ",vector(40,n,a(n)));
print("a(39529)=",a(39529)," a(7565047)=",a(7565047));
print("odd n<=100001 with a(n)=1: ",select(n->a(n)==1,vector(50000,i,2*i+1)));
quit
