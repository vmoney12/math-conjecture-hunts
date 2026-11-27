// A301534 (Sun 2018): every prime p == 7 (mod 12), p > 7, is x^2 + 3y^2 + 15*2^z with x,y,z >= 0.
// Page: verified for 7 < p < 8e9.  Usage: ./q P0 N  -> tests primes p == 7 mod 12 in (P0, N].
// Fast path uses z >= 1 only (then m = p - 15*2^z is odd): odd-only bitset of x^2+3y^2.
// Any prime with no z >= 1 hit is printed as CAND and then checked with z = 0 by brute force here.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned long long u64;
static uint8_t *B; // bit (m>>1) set iff odd m = x^2+3y^2
static int isrep(u64 m){ // brute: m = x^2+3y^2 ?
  for(u64 y=0;3*y*y<=m;y++){u64 r=m-3*y*y; u64 x=(u64)sqrtl((long double)r); while(x*x>r)x--; while((x+1)*(x+1)<=r)x++; if(x*x==r)return 1;} return 0;}
static int cnt(u64 p){int c=0; for(u64 t=15;t<p;t*=2){u64 m=p-t; for(u64 y=0;3*y*y<=m;y++){u64 r=m-3*y*y; u64 x=(u64)sqrtl((long double)r); while(x*x>r)x--; while((x+1)*(x+1)<=r)x++; if(x*x==r)c++;}} return c;}
int main(int argc,char**argv){
  u64 P0=strtoull(argv[1],0,10), N=strtoull(argv[2],0,10);
  // first 30 terms by brute force (primes == 7 mod 12 from 7)
  printf("A301534 x^2+3y^2+15*2^z, primes == 7 mod 12 in (%llu,%llu]\nfirst30:",P0,N);
  { int k=0; for(u64 p=7;k<30;p+=12){ int pr=1; for(u64 d=2;d*d<=p;d++) if(p%d==0){pr=0;break;} if(pr){printf(" %d",cnt(p));k++;} } } printf("\n"); fflush(stdout);
  u64 nb=(N>>4)+2; B=calloc(nb,1); if(!B){printf("alloc fail\n");return 1;}
  u64 ym=(u64)sqrtl((long double)N/3)+1;
  #pragma omp parallel for schedule(dynamic,64)
  for(u64 y=0;y<=ym;y++){ u64 s=3*y*y; if(s>N) continue; u64 x0=(y&1)?0:1; // opposite parity -> odd sum
    for(u64 x=x0;;x+=2){ u64 m=s+x*x; if(m>N)break; u64 i=m>>1; __atomic_fetch_or(&B[i>>3],(uint8_t)(1u<<(i&7)),__ATOMIC_RELAXED);} }
  printf("bitset built\n"); fflush(stdout);
  // base primes up to sqrt(N)
  u64 sq=(u64)sqrtl((long double)N)+2; char *bs=calloc(sq+1,1); u64 *bp=malloc(sizeof(u64)*(sq/2+10)); int nbp=0;
  for(u64 i=2;i<=sq;i++) if(!bs[i]){ bp[nbp++]=i; for(u64 j=i*i;j<=sq;j+=i) bs[j]=1; }
  u64 T[64]; int nt=0; for(u64 t=30;t<=N;t*=2) T[nt++]=t; // 15*2^z, z>=1
  const u64 SEG=1ull<<24; u64 lo0=(P0/SEG)*SEG; u64 nseg=(N-lo0)/SEG+1;
  long long tested=0, cands=0; int worst=0; u64 worstp=0;
  #pragma omp parallel reduction(+:tested,cands)
  { char *s=malloc(SEG); int lw=0; u64 lwp=0;
    #pragma omp for schedule(dynamic,1)
    for(u64 g=0; g<nseg; g++){ u64 lo=lo0+g*SEG, hi=lo+SEG; if(hi>N+1) hi=N+1; if(lo>=hi) continue;
      memset(s,0,hi-lo);
      for(int k=0;k<nbp;k++){ u64 q=bp[k]; if(q*q>=hi) break; u64 st=((lo+q-1)/q)*q; if(st<q*q) st=q*q; for(u64 j=st;j<hi;j+=q) s[j-lo]=1; }
      u64 a=lo+((7+12-(lo%12))%12); // first == 7 mod 12
      for(u64 p=a;p<hi;p+=12){ if(p<=P0||p<=7||s[p-lo]) continue; tested++;
        int ok=0,k; for(k=0;k<nt&&T[k]<p;k++){ u64 m=p-T[k]; u64 i=m>>1; if(B[i>>3]>>(i&7)&1){ok=1;break;} }
        if(ok){ if(k+1>lw){lw=k+1;lwp=p;} }
        else { int z0 = (p>15) ? isrep(p-15) : 0; cands++;
          #pragma omp critical
          { printf("CAND p=%llu z0rep=%d%s\n",p,z0, z0?"":"  <-- NO REPRESENTATION"); fflush(stdout);} } }
    }
    #pragma omp critical
    { if(lw>worst){worst=lw;worstp=lwp;} }
    free(s);
  }
  printf("DONE tested=%lld cands(no z>=1)=%lld  most z>=1 tries needed: %d at p=%llu\n",tested,cands,worst,worstp);
  return 0;
}
