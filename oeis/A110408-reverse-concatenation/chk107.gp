n=107; r=701; x=1000; j=1368;
N = r*x*(x^j-1)/(x-1) + n;
s = concat(concat(vector(j,i,Str(r))), Str(n));
print("digits match: ", Str(N)==s, "  digits: ", #Str(N));
print("ispseudoprime(N,20): ", ispseudoprime(N,20));
\\ smallest: check no smaller j gives a probable prime
m=0; for(k=1,j-1, if(ispseudoprime(r*x*(x^k-1)/(x-1)+n), m=k; break)); print("smaller prime j: ", m);
