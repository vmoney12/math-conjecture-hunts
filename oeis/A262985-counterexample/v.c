// A262985 (Sun): a(n) = #{(x,y,z) positive : n = 2^x + phi(y^2) + z(z+1)/2}. Conjecture: a(n) > 0 for n > 3 (page: verified to 1.3*10^8).
// Method: bitset of V = {phi(y^2) + T(z)} up to N (phi(y^2) = y*phi(y)), then test n - 2^x, x >= 1.
// Usage: ./v n0 N
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <omp.h>
typedef unsigned long long u64;
static u64 *Bs;
#define GB(i) ((Bs[(i)>>6]>>((i)&63))&1ULL)
int main(int c,char**v){ u64 n0=strtoull(v[1],0,10),N=strtoull(v[2],0,10);
  u64 Y=(u64)(1.26*pow((double)N,2.0/3.0))+100; /* phi(y) >= sqrt(y/2) for all y, so y*phi(y) >= N once y >= 2^(1/3) N^(2/3) */ unsigned *ph=malloc((Y+1)*sizeof(unsigned)); for(u64 i=0;i<=Y;i++) ph[i]=i;
  for(u64 p=2;p<=Y;p++) if(ph[p]==p) for(u64 m=p;m<=Y;m+=p) ph[m]-=ph[m]/p;
  u64 *F=malloc((Y+1)*8); int nf=0; for(u64 y=1;y<=Y;y++){ u64 f=y*(u64)ph[y]; if(f<N) F[nf++]=f; }
  printf("A262985: N=%llu, %d values y*phi(y) < N\n",N,nf);
  printf("first30:"); for(u64 n=1;n<=30;n++){ int r=0; for(u64 p=2;p<n;p*=2) for(int i=0;i<nf;i++){ if(p+F[i]>=n) continue; u64 t=n-p-F[i]; u64 s=(u64)sqrt(8.0*t+1); while(s*s>8*t+1)s--; while((s+1)*(s+1)<=8*t+1)s++; if(s*s==8*t+1) r++; } printf(" %d",r);} printf("\n"); fflush(stdout);
  Bs=calloc(N/64+2,8); if(!Bs){fprintf(stderr,"alloc\n");return 1;}
  #pragma omp parallel for schedule(dynamic,64)
  for(int i=0;i<nf;i++){ u64 f=F[i]; for(u64 z=1;;z++){ u64 s=f+z*(z+1)/2; if(s>N) break; __atomic_fetch_or(&Bs[s>>6],1ULL<<(s&63),__ATOMIC_RELAXED);} }
  printf("bitset built\n"); fflush(stdout);
  u64 zz=0; int most=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:zz) reduction(max:most)
  for(u64 blk=n0>>24;blk<=(N>>24);blk++){ u64 lo=blk<<24,hi=lo+(1ULL<<24); if(lo<n0) lo=n0; if(hi>N+1) hi=N+1;
    for(u64 n=lo;n<hi;n++){ if(n<4) continue; int ok=0,x=0; for(u64 p=2;p<n;p*=2){ x++; if(GB(n-p)){ok=1;break;} }
      if(ok){ if(x>most) most=x; } else { zz++;
        #pragma omp critical
        { printf("ZERO n=%llu\n",n); fflush(stdout);} } } }
  printf("DONE zeros=%llu most_x_tried=%d\n",zz,most); }
