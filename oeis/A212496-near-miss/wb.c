// Windowed A212496 sieve: given b(x0) (from fast.c), accumulate b(n) for x0<n<=x1, track max S=sqrt(n) b(n) and min S+loglog n.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef long long ll;
int main(int argc,char**argv){ ll x0=atoll(argv[1]), x1=atoll(argv[2]); long double b=strtold(argv[3],0); const ll S=1<<22;
  ll sq=(ll)sqrt((double)x1)+2; char *isc=calloc(sq+1,1); ll *pr=malloc(sizeof(ll)*sq); int np=0;
  for(ll i=2;i<=sq;i++) if(!isc[i]){ pr[np++]=i; for(ll j=i*i;j<=sq;j+=i) isc[j]=1; }
  float *lg=malloc(S*4); uint8_t *par=malloc(S); float *lp=malloc(np*4); for(int i=0;i<np;i++) lp[i]=log2((double)pr[i]);
  double maxS=-1e9; ll maxSn=0, viol=0; double minM=1e9; ll minMn=0;
  for(ll L=x0+1; L<=x1; L+=S){ ll R=L+S; if(R>x1+1) R=x1+1; ll len=R-L; memset(lg,0,len*4); memset(par,0,len);
    for(int i=0;i<np;i++){ ll p=pr[i]; if(p*p>=R) break; for(ll q=p; q<R; q*=p){ ll st=((L+q-1)/q)*q; for(ll m=st;m<R;m+=q){ par[m-L]^=1; lg[m-L]+=lp[i]; } if(q>(R-1)/p) break; } }
    for(ll i=0;i<len;i++){ ll n=L+i; int pa=par[i]; if(lg[i] < (float)(log2((double)n)-4.0)) pa^=1;
      int c = ((n&1) ^ pa) ? -1 : 1; b += (long double)(c/(double)n);
      double s=(double)b*sqrt((double)n); if(s>maxS){maxS=s;maxSn=n;} if(s>=-1.0) viol++;
      double M=s+log(log((double)n)); if(M<minM){minM=M;minMn=n;} }
  }
  printf("window (%lld,%lld] b(x1)=%.18Le\nmax S=%.6f at n=%lld ; count S>=-1: %lld ; min S+loglog=%.6f at n=%lld\n",x0,x1,b,maxS,maxSn,viol,minM,minMn);
}
