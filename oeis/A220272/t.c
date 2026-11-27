// A220272 (Sun 2012): n = x^2 + y (x,y>0) with m*x*y + r prime; thresholds T(m,r): every n > T works.
// usage: ./t n0 n1   -> for each (m,r), list failures in [n0,n1] above (and the largest at/below) threshold
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef uint64_t u64; typedef __uint128_t u128;
static inline u64 mulm(u64 a,u64 b,u64 m){return (u128)a*b%m;}
static inline u64 powm(u64 a,u64 e,u64 m){u64 r=1;a%=m;while(e){if(e&1)r=mulm(r,a,m);a=mulm(a,a,m);e>>=1;}return r;}
static int sp[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
static int isprime(u64 n){
  if(n<2) return 0;
  for(int i=0;i<25;i++){ if(n==(u64)sp[i]) return 1; if(n%sp[i]==0) return 0; }
  if(n<97*97) return 1;
  u64 d=n-1; int s=0; while(!(d&1)){d>>=1;s++;}
  static const u64 B[7]={2,325,9375,28178,450775,9780504,1795265022};
  for(int i=0;i<7;i++){u64 a=B[i]%n; if(a==0) continue; u64 x=powm(a,d,n); if(x==1||x==n-1) continue; int ok=0; for(int j=1;j<s;j++){x=mulm(x,x,n); if(x==n-1){ok=1;break;}} if(!ok) return 0;}
  return 1;
}
int main(int argc,char**argv){
  u64 n0=strtoull(argv[1],0,10), n1=strtoull(argv[2],0,10);
  // (m,r,T): T = page threshold; (2,-1,2) is the main conjecture; mode 1 = refinement x <= y
  int M[13]={2,2,1,1,2,3,3,4,4,5,5,6,6}, R[13]={-1,-1,-1,1,1,-1,1,-1,1,-1,1,-1,1};
  u64 T[13]={2,2,12782,15372,488,5948,2558,92,822,21702,6164,777,952}; int mode[13]={0,1,0,0,0,0,0,0,0,0,0,0,0};
  for(int t=0;t<13;t++){
    long long m=M[t], r=R[t]; u64 above=0, largest_at_or_below=0, maxx=0;
    #pragma omp parallel for schedule(dynamic,4096) reduction(+:above) reduction(max:largest_at_or_below,maxx)
    for(u64 n=n0;n<=n1;n++){
      int f=0; u64 x;
      for(x=1;x*x<n;x++){ u64 y=n-x*x; if(mode[t]&&x>y) break; long long v=(long long)(m*x*y)+r; if(v>=2&&isprime((u64)v)){f=1;break;} }
      if(f){ if(x>maxx) maxx=x; }
      else { if(n>T[t]){ above++;
          #pragma omp critical
          printf("  FAIL (m,r)=(%lld,%lld)%s n=%llu\n",m,r,mode[t]?" x<=y":"",(unsigned long long)n); }
        else if(n>largest_at_or_below) largest_at_or_below=n; }
    }
    printf("(m,r)=(%lld,%+lld)%s threshold %llu: n=%llu..%llu failures above threshold=%llu, largest failure at/below threshold=%llu, max x needed=%llu\n",m,r,mode[t]?" x<=y":"",(unsigned long long)T[t],(unsigned long long)n0,(unsigned long long)n1,(unsigned long long)above,(unsigned long long)largest_at_or_below,(unsigned long long)maxx);
    fflush(stdout);
  }
  return 0;
}
