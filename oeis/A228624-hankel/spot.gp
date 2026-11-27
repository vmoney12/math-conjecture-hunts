default(parisize, 2000000000);
p = 1000000007;
H(n,d) = matrix(n,n,i,j, Mod(if(d==2, issquare(i+j), ispower(i+j,3)), p));
{ for(d=2,3, foreach([21,22,176,177,500,1000,1777,2000], n, my(t=getabstime()); my(D=matdet(H(n,d))); print("d=",d," n=",n," det mod p = ",lift(D)," (",getabstime()-t," ms)"))); }
\q
