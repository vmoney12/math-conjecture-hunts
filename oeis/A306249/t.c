// A306249 (Sun 2019). Conj 1: every n>=0 is x(2x-1)+y(3y-1)+z(4z-1)+w(5w-1), x,y,z>=0, w in {0,1} (page: verified to 1e6).
// Conj 2 (same page): every n>=0 is x(x-1)+y(2y-1)+z(3z-1)+w(4w-1), x,y,z,w>=0.    usage ./t N
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
typedef uint64_t u64; typedef uint32_t u32;
static inline u64 get64(const u64*b,u64 pos){u64 i=pos>>6,o=pos&63; return o? (b[i]>>o)|(b[i+1]<<(64-o)) : b[i];}
static inline int getb(const u64*b,u64 i){return (b[i>>6]>>(i&63))&1;}
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y;}
static u64 f(u64 c,u64 x){return x*(c*x-1);} // x(cx-1)
// build bitmap of {f(c1,x)+f(c2,y)} <= N
static u64* build(u64 N,u64 c1,u64 c2){ u64 W=N/64+4; u64 *B=calloc(W,8);
  u64 nx=0; while(f(c1,nx)<=N) nx++;
  #pragma omp parallel for schedule(dynamic,64)
  for(u64 x=0;x<nx;x++){ u64 a=f(c1,x); for(u64 y=0;;y++){ u64 s=a+f(c2,y); if(s>N) break; __atomic_fetch_or(&B[s>>6],1ULL<<(s&63),__ATOMIC_RELAXED);} }
  return B; }
static void test(const char*name,u64 N,u64 *B,u64 *sh,u64 nsh){
  // every n in [0,N] needs some shift s<=n with B[n-s]
  const u64 BL=65536,NW=BL/64; u64 nblk=(N+1+BL-1)/BL; u64 fails=0,maxk=0,fb=0;
  #pragma omp parallel for schedule(dynamic,8) reduction(+:fails,fb) reduction(max:maxk)
  for(u64 bi=0;bi<nblk;bi++){ u64 Bs=bi*BL; u64 rem[1024]; u32 idx[1024]; u32 nz=0;
    for(u64 w=0;w<NW;w++){ u64 lo=Bs+w*64; u64 x=~0ULL; if(lo>N) x=0; else if(lo+63>N) x=(~0ULL)>>(63-(N-lo)); rem[w]=x; if(x) idx[nz++]=w; }
    u64 k=0; for(;k<nsh&&nz&&sh[k]+64<=Bs;k++){ u64 s=sh[k]; u32 nn=0; for(u32 t=0;t<nz;t++){u32 w=idx[t]; rem[w]&=~get64(B,Bs+w*64-s); if(rem[w]) idx[nn++]=w;} nz=nn; }
    if(k>maxk) maxk=k;
    for(u32 t=0;t<nz;t++){u32 w=idx[t]; u64 x=rem[w]; while(x){int bb=__builtin_ctzll(x); x&=x-1; u64 n=Bs+w*64+bb; fb++; int ok=0;
      for(u64 j=0;j<nsh&&sh[j]<=n&&!ok;j++) if(getb(B,n-sh[j])) ok=1;
      if(!ok){ fails++;
        #pragma omp critical
        {printf("  %s FAIL n=%llu\n",name,(unsigned long long)n); fflush(stdout);} } } } }
  printf("%s: DONE n=0..%llu fails=%llu fallback=%llu max_shift_index=%llu (shift %llu)\n",name,(unsigned long long)N,(unsigned long long)fails,(unsigned long long)fb,(unsigned long long)maxk,(unsigned long long)(maxk<nsh?sh[maxk]:0)); fflush(stdout); }
int main(int argc,char**argv){
  u64 N=strtoull(argv[1],0,10);
  // exact a(0..39) for conj 1 by brute force
  printf("a(0..39):"); for(u64 n=0;n<40;n++){int c=0; for(u64 w=0;w<2;w++) for(u64 z=0;f(4,z)+f(5,w)<=n;z++) for(u64 y=0;f(3,y)+f(4,z)+f(5,w)<=n;y++) for(u64 x=0;f(2,x)+f(3,y)+f(4,z)+f(5,w)<=n;x++) if(f(2,x)+f(3,y)+f(4,z)+f(5,w)==n) c++; printf(" %d",c);} printf("\n"); fflush(stdout);
  // conj 1: B = {x(2x-1)+y(3y-1)}, shifts z(4z-1) and z(4z-1)+4
  { u64 *B=build(N,2,3); u64 cnt=0; for(u64 i=0;i<=N;i++) cnt+=getb(B,i); printf("conj1: |{x(2x-1)+y(3y-1)} <= N| = %llu\n",(unsigned long long)cnt); fflush(stdout);
    u64 nsh=0,*sh=malloc(sizeof(u64)*400000); for(u64 z=0;f(4,z)<=N&&nsh<399990;z++){ sh[nsh++]=f(4,z); if(f(4,z)+4<=N) sh[nsh++]=f(4,z)+4; } qsort(sh,nsh,8,cmp);
    test("conj1",N,B,sh,nsh); free(B); free(sh); }
  // conj 2: B = {x(x-1)+y(2y-1)}, shifts z(3z-1)+w(4w-1)
  { u64 *B=build(N,1,2); u64 cnt=0; for(u64 i=0;i<=N;i++) cnt+=getb(B,i); printf("conj2: |{x(x-1)+y(2y-1)} <= N| = %llu\n",(unsigned long long)cnt); fflush(stdout);
    u64 SM=20000000; u64 cap=4000000,nsh=0,*sh=malloc(8*cap); for(u64 z=0;f(3,z)<=SM;z++) for(u64 w=0;f(3,z)+f(4,w)<=SM;w++){ if(nsh==cap){cap*=2; sh=realloc(sh,8*cap);} sh[nsh++]=f(3,z)+f(4,w);} qsort(sh,nsh,8,cmp);
    u64 m=0; for(u64 i=0;i<nsh;i++) if(!m||sh[i]!=sh[m-1]) sh[m++]=sh[i]; nsh=m;
    test("conj2",N,B,sh,nsh); free(B); free(sh); }
  return 0; }
