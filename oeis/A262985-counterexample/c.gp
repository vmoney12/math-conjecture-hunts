\\ Independent check of A262985 at n: loop over z (triangular) and x, test whether the rest is y*eulerphi(y).
n=4570188846;
Y=floor((sqrt(2)*n)^(2/3))+10;
L=List(); for(y=1,Y, my(f=y*eulerphi(y)); if(f<n, listput(L,f))); S=Set(L);
print("values y*phi(y) < n: ",#S);
w(m)=my(c=0); for(x=1,logint(m,2), my(r=m-2^x); for(z=1,sqrtint(2*r)+1, my(t=z*(z+1)/2); if(t<r && setsearch(S,r-t), c++))); c;
print("a(n) = ",w(n));
print("first30: ",vector(30,k,w(k)));
