ispal(n)={my(d=digits(n));d==Vecrev(d)};
chk(N)={my(f=factor(N),ok=ispal(N),om=0);for(i=1,#f~,om+=f[i,2];if(!ispal(f[i,1])||!isprime(f[i,1]),ok=0));print(N," palindrome=",ispal(N)," factors=",f," Omega=",om," all-palindromic-primes=",ok)};
chk(29336368511586363392);
chk(409597400909004795904);
chk(67398707722770789376);
chk(67949044855844094976);
