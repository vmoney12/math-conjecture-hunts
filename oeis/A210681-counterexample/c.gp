\\ A210681 item (1): even m > 10 as a sum of four elements of S = {prime p: p-1, p+1 practical}. PARI check.
prac(n)={my(f,s=1,p,e); if(n==1,return(1)); if(n%2,return(0)); f=factor(n); for(i=1,#f~, p=f[i,1]; e=f[i,2]; if(p>s+1,return(0)); s*=(p^(e+1)-1)/(p-1)); 1};
S=select(p->isprime(p)&&prac(p-1)&&prac(p+1),[1..10000]);
print("S up to 10000 starts: ",S[1..20]);
\\ sums of two, then four
two=vector(10000); for(i=1,#S,for(j=i,#S,s=S[i]+S[j]; if(s<=10000,two[s]=1)));
four(m)={for(s=1,m-1,if(two[s]&&m-s>=1&&two[m-s],return(1))); 0};
bad=[]; forstep(m=12,10000,2,if(!four(m),bad=concat(bad,m)));
print("even m in [12,10000] not a sum of four elements of S: ",bad);
print("two-sums hitting 450: ",[s|s<-[1..449],two[s]&&two[450-s]]);
quit
