\\ Second path: enumerate c (pentagonal part), test d(7d+r)/2 by 56m+r^2 square with root = +-r mod 14.
isg(m,r)={my(s); if(m<0,return(0)); if(!issquare(56*m+r^2,&s),return(0)); ((s-r)%14==0) + ((s+r)%14==0 && s!=r) ;}
cnt(n,B1,B2,r)={my(t=0,x,y,P,m,c,f);
  x=1; while(x^2<=n, y=x; while(y^2<=n, P=y^2; m=n-P;
     for(c=-sqrtint(m)-2, sqrtint(m)+2, f=c*(3*c+1)/2; if(f<=m, t+=isg(m-f,r)));
     y*=B2); x*=B1); t}
print("A308644 C1 form (3^a5^b)^2 + pent + d(7d+3)/2:");
for(i=1,2, n=[108011768,442043442][i]; print(n," ",[cnt(n-1,3,5,3),cnt(n,3,5,3),cnt(n+1,3,5,3)]));
print("A308644 C2 r=3 form (3^a4^b)^2 + pent + d(7d+3)/2:");
n=7654105; print(n," ",[cnt(n-1,3,4,3),cnt(n,3,4,3),cnt(n+1,3,4,3)]);
print("sanity: data form r=1 with 3,5, n=1..30:");
print(vector(30,k,cnt(k,3,5,1)));
