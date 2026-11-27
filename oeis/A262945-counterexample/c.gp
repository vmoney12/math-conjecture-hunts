\\ A262945 third check, following the page's own Mathematica test: m triangular (8m+1 square) or pentagonal (24m+1 = s^2, s = 5 mod 6)
SQ(m)=m>=0 && (issquare(8*m+1) || (issquare(24*m+1,&s) && s%6==5));
a(n)=my(r=0);for(x=0,sqrtint(sqrtint(n)),for(y=0,sqrtint((n-x^4)\2),if(SQ(n-x^4-2*y^2),r++)));r;
print("a(0..40): ",vector(41,n,a(n-1)));
print("a(35750)=",a(35750),"  a(254702)=",a(254702),"  a(283457)=",a(283457));
w=[];for(n=35751,300000,if(a(n)==1,w=concat(w,n)));print("n in (35750, 300000] with a(n)=1: ",w);
quit
