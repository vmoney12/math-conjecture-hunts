a(n)=my(c=0,s,w=[]);for(m=1,64,if(2^m-m>=n,break);for(k=1,m,s=(2^k-k)+(2^m-m);if(s<=n-2&&isprime(n-s),c++;w=concat(w,[[k,m,n-s]]))));[c,w]
for(i=1,5,my(n=[39529,7565047,16705597,132736885,326308483][i]);print(n," ",a(n)));
quit
