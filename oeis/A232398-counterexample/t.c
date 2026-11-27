// A232398 (Sun 2013): n = p + (2^k - k) + (2^m - m), p prime, 0 < k <= m   [form 1]
//   and the page's second guess: n = p + (2^k + k) + (2^m + m), k, m >= 0   [form 2]
// Usage: ./t form n0 N need   (need = 1: report n with no rep; need = 2: also report odd n with exactly one rep)
// Per block of B consecutive n: sieve odd primes in [lo-W, hi]; then for each pair sum s ascending, test n-s for
// every n still short of `need` reps (list compacted as it shrinks). Sums past the window: Miller-Rabin.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static u64 mulm(u64 a,u64 b,u64 m){return (u128)a*b%m;}
static u64 powm(u64 a,u64 e,u64 m){u64 r=1;a%=m;while(e){if(e&1)r=mulm(r,a,m);a=mulm(a,a,m);e>>=1;}return r;}
static int isprime64(u64 n){ if(n<2) return 0; static const u64 sp[]={2,3,5,7,11,13,17,19,23,29,31,37};
  for(int i=0;i<12;i++){ if(n==sp[i]) return 1; if(n%sp[i]==0) return 0; }
  u64 d=n-1; int r=0; while(!(d&1)){d>>=1;r++;}
  static const u64 B[]={2,325,9375,28178,450775,9780504,1795265022};
  for(int i=0;i<7;i++){ u64 a=B[i]%n; if(a==0) continue; u64 x=powm(a,d,n); if(x==1||x==n-1) continue; int ok=0;
    for(int j=1;j<r;j++){ x=mulm(x,x,n); if(x==n-1){ok=1;break;} } if(!ok) return 0; } return 1; }
int main(int argc,char**argv){
  int form=atoi(argv[1]); u64 n0=strtoull(argv[2],0,10), N=strtoull(argv[3],0,10); int need=atoi(argv[4]);
  u64 v[70]; int nv=0; for(int k=(form==1?1:0);k<64;k++){ u64 x=(form==1)?(1ULL<<k)-k:(1ULL<<k)+k; if(x>N) break; v[nv++]=x; }
  u64 *S=malloc(sizeof(u64)*nv*nv); int ns=0; for(int i=0;i<nv;i++) for(int j=i;j<nv;j++) if(v[i]+v[j]<=N) S[ns++]=v[i]+v[j];
  // sort ascending (multiplicity kept: a(n) counts pairs)
  for(int i=1;i<ns;i++){ u64 x=S[i]; int j=i-1; while(j>=0&&S[j]>x){S[j+1]=S[j];j--;} S[j+1]=x; }
  u64 P=(u64)sqrtl((long double)N)+2; char*c=calloc(P+1,1); unsigned*pr=malloc(4*(P/2+10)); int np=0;
  for(u64 i=2;i<=P;i++) if(!c[i]){ if(i>2) pr[np++]=i; for(u64 j=i*i;j<=P;j+=i) c[j]=1; }
  const u64 B=1ULL<<24, W=1ULL<<27; u64 nb=(N-n0)/B+1; u64 zeros=0, ones=0, mrtests=0; int maxs=0;
  fprintf(stderr,"form %d: %d values, %d pair sums, n=%llu..%llu need=%d\n",form,nv,ns,n0,N,need);
  #pragma omp parallel reduction(+:zeros,ones,mrtests)
  {
    unsigned char *sv=malloc((W+B)/2+8); u64 *L=malloc(8*B); unsigned char *cnt=malloc(B);
    #pragma omp for schedule(dynamic,1)
    for(u64 bi=0;bi<nb;bi++){
      u64 lo=n0+bi*B; if(lo>N) continue; u64 hi=lo+B-1; if(hi>N) hi=N;
      u64 base=(lo>W)?lo-W:0; if(!(base&1)) base++;  // sv[i] <-> odd number base+2i
      u64 len=(hi-base)/2+1; memset(sv,1,len);
      for(int k=0;k<np;k++){ u64 p=pr[k], p2=p*p; if(p2>hi) break; u64 st;
        if(p2>=base) st=p2; else { st=(base+p-1)/p*p; if(!(st&1)) st+=p; }
        for(u64 x=(st-base)/2;x<len;x+=p) sv[x]=0; }
      if(base==1) sv[0]=0;
      int nl=0; for(u64 n=lo;n<=hi;n++){ L[nl++]=n; cnt[n-lo]=0; }
      int si; for(si=0;si<ns && nl>0;si++){ u64 s=S[si]; int m=0;
        for(int t=0;t<nl;t++){ u64 n=L[t]; int ok=0;
          if(n>=s+2){ u64 q=n-s; if(q==2) ok=1; else if(q&1){ if(q>=base) ok=sv[(q-base)/2]; else { ok=isprime64(q); mrtests++; } } }
          if(ok) cnt[n-lo]++;
          int keep=cnt[n-lo]<need; if(need==2 && !(n&1) && cnt[n-lo]>=1) keep=0;
          if(keep) L[m++]=n; }
        nl=m; }
      #pragma omp critical
      { if(si>maxs) maxs=si;
        for(int t=0;t<nl;t++){ u64 n=L[t]; if(cnt[n-lo]==0){ zeros++; printf("ZERO %llu\n",n);} else { ones++; printf("ONE %llu\n",n);} }
        fflush(stdout); }
    }
  }
  printf("DONE form=%d n=%llu..%llu need=%d zeros=%llu odd_ones=%llu max_sums_used=%d of %d mr_tests=%llu\n",form,n0,N,need,zeros,ones,maxs,ns,mrtests);
}
