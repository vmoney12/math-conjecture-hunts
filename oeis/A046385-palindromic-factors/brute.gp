\\ brute force: every palindrome of length L whose first half starts in [a0,a1); print "Omega N" if every prime factor is a palindrome
ispal(n)={my(d=digits(n));d==Vecrev(d)};
mk(a,L)={my(d=digits(a),h=#d,r);r=if(L%2,Vecrev(d[1..h-1]),Vecrev(d));fromdigits(concat(d,r))};
run(L,a0,a1)={my(N,f,ok,om);for(a=a0,a1-1,N=mk(a,L);f=factor(N);ok=1;om=0;for(i=1,#f~,if(!ispal(f[i,1]),ok=0;break);om+=f[i,2]);if(ok,print(om," ",N)))};
