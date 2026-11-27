default(parisizemax, 2000000000);
a(n)=for(m=2,20000,my(v=m^n-n);if(v>1&&ispseudoprime(v),return(v)));-1;
w=[2,2,5,0,1019,15619,2799359999993,6553,503,16679880978191,8293509467471861,244140613,8179,152736582765019941952958691637187,5097655355238390956017,0,18909044154723310956357640154206945542127];
ok=1;for(n=1,17,if(n==4||n==16,next);if(a(n)!=w[n],ok=0;print("MISMATCH ",n)));print("page terms n<=17 (except zeros 4,16) match: ",ok);
print(factor(x^27-27));
g=1;for(m=2,100000,my(f=m^9-3,v=m^27-27);if(v%f!=0||f<=1||f>=v,g=0;print("BAD ",m)));print("m^9-3 is a proper divisor of m^27-27 for 2<=m<=1e5: ",g);
for(n=18,30,my(r=a(n));print("n=",n," least prime ",if(r<0,"none for m<=20000",Str("m^n-n, ",#digits(r)," digits"))));
L=List();for(n=2,1000,fordiv(n,d,if(isprime(d)&&ispower(n,d),listput(L,n);break)));print("n<=1000 with x^n-n reducible (n a p-th power, p prime dividing n): ",Vec(L));
print("not even squares: ",select(n->!(issquare(n)&&n%2==0),Vec(L)));
\q
