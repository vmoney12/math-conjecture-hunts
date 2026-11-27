default(parisizemax, 2000000000);
L = 5040;
D = divisors(L);
{
for(i=1,#D, j=D[i]; if(j==1, next);
  x = polcyclo(j,10);
  g = gcd(x, j); \\ intrinsic factor
  y = x;
  if(g>1, while(gcd(y,j)>1, y = y/gcd(y,j)));
  if(j<=120 || eulerphi(j) <= 160,
    F = alarm(25, factor(y)); if(type(F)=="t_ERROR", F=[;]);
    if(#F==0, F = factor(y, 10^6)),
    F = factor(y, 10^6));
  for(r=1, #F~, p=F[r,1];
    pr = if(ispseudoprime(p),1,0);
    o = if(pr, znorder(Mod(10,p)), -1);
    print(j," ",p," ",pr," ",o, " ", #Str(p)));
  if(g>1, print("intr ",j," ",g));
);
}
\q
