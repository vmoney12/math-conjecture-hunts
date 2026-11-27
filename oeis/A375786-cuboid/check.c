#include <stdio.h>
#include <math.h>
typedef long long ll;
static ll spf(ll m){ for(ll p=2;p*p<=m;p++) if(m%p==0) return p; return m; }
int main(){ int bad=0;
 for(ll n=1;n<=3000;n++){ ll S=3*n*n, best=-1, ba=0,bb=0, fa=-1,fb=-1,fv=-1;
  for(ll a=1;3*a*a<=S;a++){ ll M=a*a+S; for(ll d=2*a; d*d<=M; d++) if(M%d==0){ ll b=d-a,c=M/d-a; ll V=a*b*c;
     if(fa<0){fa=a;fb=b;fv=V;} if(best<0||V<best){best=V;ba=a;bb=b;} } }
  // closed form
  ll cf; if(n%2) cf=(3*n*n-1)/2; else { ll M=3*n*n+1; ll d=spf(M); cf = (d==M)? 3*n*n-4 : (d-1)*(M/d-1); }
  if(fv!=best || cf!=best){ bad++; if(bad<5) printf("n=%lld best=%lld first=%lld cf=%lld\n",n,best,fv,cf);} }
 printf("bad=%d\n",bad); }
