// A212496 (Sun 2012): b(n) = sum_{k<=n} (-1)^(k-Omega(k))/k. Claims: b(n) < 0 (n>=1); b(n) < -1/sqrt(n) (n>1); b(n) > -log(log n)/sqrt(n) (n>2008).
// Track S(n) = sqrt(n) b(n): max S (claim: < -1) and min S + loglog n (claim: > 0 for n > 2008).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef long long ll;
int main(int argc,char**argv){ ll N=atoll(argv[1]); const ll S=1<<22;
  ll sq=(ll)sqrt((double)N)+2; char *isc=calloc(sq+1,1); ll *pr=malloc(sizeof(ll)*sq); int np=0;
  for(ll i=2;i<=sq;i++) if(!isc[i]){ pr[np++]=i; for(ll j=i*i;j<=sq;j+=i) isc[j]=1; }
  float *lg=malloc(S*4); uint8_t *par=malloc(S); float *lp=malloc(np*4); for(int i=0;i<np;i++) lp[i]=log2((double)pr[i]);
  long double b=0; ll n0=1;
  double maxS=-1e9; ll maxSn=0; double minM=1e9; ll minMn=0; // M = S + loglog n
  double decmax[40], decmin[40]; ll decmaxn[40], decminn[40]; for(int i=0;i<40;i++){decmax[i]=-1e9;decmin[i]=1e9;}
  ll posb=0, firstpos=0, viol2=0, viol3=0;
  for(ll L=1; L<=N; L+=S){ ll R=L+S; if(R>N+1) R=N+1; ll len=R-L; memset(lg,0,len*4); memset(par,0,len);
    for(int i=0;i<np;i++){ ll p=pr[i]; if(p*p>=R) break; for(ll q=p; q<R; q*=p){ ll st=((L+q-1)/q)*q; for(ll m=st;m<R;m+=q){ par[m-L]^=1; lg[m-L]+=lp[i]; } if(q>(R-1)/p) break; } }
    double ll2=log(log((double)(L>16?L:16)));
    for(ll i=0;i<len;i++){ ll n=L+i; int pa=par[i]; if(n>1 && lg[i] < (float)(log2((double)n)-4.0)) pa^=1; // one prime factor > sqrt left
      int c = ((n&1) ^ pa) ? -1 : 1; // (-1)^(n - Omega)
      b += (long double)(c/(double)n);
      if(b>=0){ posb++; if(!firstpos) firstpos=n; }
      double s = (double)b*sqrt((double)n);
      if(n>1){ if(s>maxS){maxS=s;maxSn=n;} if(s>=-1.0) viol2++; }
      int d=(int)log10((double)n); if(s>decmax[d]){decmax[d]=s;decmaxn[d]=n;} if(s<decmin[d]){decmin[d]=s;decminn[d]=n;}
      if(n>2008){ double M=s+log(log((double)n)); if(M<minM){minM=M;minMn=n;} if(M<=0) viol3++; }
    }
  }
  printf("N=%lld b(N)=%.15Le\n",N,b);
  printf("b>=0 count=%lld first=%lld\n",posb,firstpos);
  printf("max S over 1<n<=N: %.6f at n=%lld ; count S>=-1: %lld\n",maxS,maxSn,viol2);
  printf("min S+loglog n over n>2008: %.6f at n=%lld ; count <=0: %lld\n",minM,minMn,viol3);
  for(int d=0;d<40;d++) if(decmax[d]>-1e8) printf("decade 10^%d: S in [%.5f (n=%lld), %.5f (n=%lld)]\n",d,decmin[d],decminn[d],decmax[d],decmaxn[d]);
}
