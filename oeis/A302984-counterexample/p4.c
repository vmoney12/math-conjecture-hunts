// n = A x^2 + B y^2 + u*2^z + v*2^w, x,y,z,w >= 0 (A302982: A=1,B=5,u=1,v=3; A302984: 1,2,1,5; A303637 check: 1,1,1,5).
// Usage: ./p4 A B u v n0 N  -> ZERO for n0<=n<=N with no representation. first30 counts (x,y ordered unless A==B, then x<=y).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
typedef unsigned long long u64;
static u64 *Bs;
static int cmpu(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
#define GB(i) ((Bs[(i)>>6]>>((i)&63))&1ULL)
int main(int c,char**v){
  u64 A=atoll(v[1]),B=atoll(v[2]),U=atoll(v[3]),W=atoll(v[4]),n0=strtoull(v[5],0,10),N=strtoull(v[6],0,10);
  Bs=calloc(N/64+2,8); if(!Bs){fprintf(stderr,"alloc\n");return 1;}
  u64 xm=(u64)sqrtl((long double)N/A)+1;
  #pragma omp parallel for schedule(dynamic,256)
  for(u64 x=0;x<=xm;x++){ u64 ax=A*x*x; if(ax>N) continue; for(u64 y=0;;y++){ u64 s=ax+B*y*y; if(s>N) break; __atomic_fetch_or(&Bs[s>>6],1ULL<<(s&63),__ATOMIC_RELAXED);} }
  static u64 Q[8192]; int np=0;
  for(u64 a=U;a<=N;a*=2) for(u64 b=W;a+b<=N;b*=2) Q[np++]=a+b;
  qsort(Q,np,8,cmpu);
  printf("form %llux^2+%lluy^2 + %llu*2^z + %llu*2^w, n=%llu..%llu, npairs=%d\n",A,B,U,W,n0,N,np);
  printf("first30:"); for(u64 n=1;n<=30;n++){ int r=0; for(u64 x=0;A*x*x<=n;x++) for(u64 y=(A==B?x:0);A*x*x+B*y*y<=n;y++) for(int i=0;i<np;i++) if(A*x*x+B*y*y+Q[i]==n) r++; printf(" %d",r);} printf("\n"); fflush(stdout);
  u64 z=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:z)
  for(u64 blk=n0>>24;blk<=(N>>24);blk++){ u64 lo=blk<<24,hi=lo+(1ULL<<24); if(lo<n0) lo=n0; if(hi>N+1) hi=N+1;
    for(u64 n=lo;n<hi;n++){ int ok=0; for(int i=0;i<np&&Q[i]<=n;i++) if(GB(n-Q[i])){ok=1;break;}
      if(!ok){ z++;
        #pragma omp critical
        { printf("ZERO n=%llu\n",n); fflush(stdout);} } } }
  printf("DONE zeros=%llu\n",z);
}
