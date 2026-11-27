// A272336 (Sun 2016), per the page's Mathematica: a(n) = #{(x,y,z,w): x,y,w>=0, z>=1, n = x^2+y^2+z^2+w^2, x^4 + y^3 z a square}.
// (i) a(n)>0 for n>0; a(n)=1 only for 23,31,71,191,271,391,503,943,1591,2351,2791,4791,8863,9983 and 4^k*{1,7,79}.
// (ii) for (a,b) in {(1,1),(1,15),(1,20),(1,36),(1,60),(9,260)}: every n>0 is x^2+y^2+z^2+w^2 (x,y,z,w>=0) with w>0 (or with z>0) and a x^4 + b y^3 z a square.
// usage ./t N1 N2   ((i) to N1, (ii) to N2)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef uint64_t u64; typedef unsigned __int128 u128;
static unsigned char q64[64],q63[63],q65[65],q11[11];
static inline int issq(u64 E){ if(!q64[E&63]) return 0; if(!q63[E%63]||!q65[E%65]||!q11[E%11]) return 0;
  u64 r=(u64)sqrtl((long double)E); while(r*r>E) r--; while((r+1)*(r+1)<=E) r++; return r*r==E; }
static int good(u64 n){ static const u64 L[14]={23,31,71,191,271,391,503,943,1591,2351,2791,4791,8863,9983}; for(int i=0;i<14;i++) if(n==L[i]) return 1;
  while(n%4==0) n/=4; return n==1||n==7||n==79; }
static int cmpu(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y;}
static u64 isqrt64(u64 n){ u64 r=(u64)sqrtl((long double)n); while(r*r>n) r--; while((r+1)*(r+1)<=n) r++; return r; }
int main(int argc,char**argv){
  u64 N=strtoull(argv[1],0,10), N2=strtoull(argv[2],0,10);
  for(u64 i=0;i<64;i++) q64[i*i%64]=1; for(u64 i=0;i<63;i++) q63[i*i%63]=1; for(u64 i=0;i<65;i++) q65[i*i%65]=1; for(u64 i=0;i<11;i++) q11[i*i%11]=1;
  printf("a(1..80):"); for(u64 n=1;n<=80;n++){ int c=0; for(u64 x=0;x*x<=n;x++) for(u64 y=0;x*x+y*y<=n;y++) for(u64 z=1;x*x+y*y+z*z<=n;z++){ u64 r=n-x*x-y*y-z*z; u64 w=isqrt64(r); if(w*w==r && issq(x*x*x*x+y*y*y*z)) c++; } printf(" %d",c);} printf("\n"); fflush(stdout);
  unsigned char *C=calloc(N+1,1); u64 xm=isqrt64(N); u64 valid=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:valid)
  for(u64 x=0;x<=xm;x++){ u64 x4=x*x*x*x; for(u64 y=0;x*x+y*y+1<=N;y++){ u64 base=x*x+y*y, y3=y*y*y; u64 E=x4+y3;
      for(u64 z=1;base+z*z<=N;z++,E+=y3){ if(issq(E)){ valid++; u64 m=base+z*z; unsigned char v=__atomic_load_n(&C[m],__ATOMIC_RELAXED); while(v<2 && !__atomic_compare_exchange_n(&C[m],&v,v+1,0,__ATOMIC_RELAXED,__ATOMIC_RELAXED)); } } } }
  printf("(i) N=%llu valid triples=%llu\n",(unsigned long long)N,(unsigned long long)valid); fflush(stdout);
  u64 zeros=0, ones=0, bad=0, missing=0; u64 *zl=malloc(8*1000), *ol=malloc(8*1000000);
  #pragma omp parallel for schedule(dynamic,65536) reduction(+:bad)
  for(u64 n=1;n<=N;n++){ int c=0; for(u64 w=0;w*w<=n;w++){ c+=C[n-w*w]; if(c>=2) break; }
    if(c==0){ u64 i=__atomic_fetch_add(&zeros,1,__ATOMIC_RELAXED); if(i<1000) zl[i]=n; }
    else if(c==1){ if(!good(n)) bad++; u64 i=__atomic_fetch_add(&ones,1,__ATOMIC_RELAXED); if(i<1000000) ol[i]=n; } }
  u64 no=ones<1000000?ones:1000000; qsort(ol,no,8,cmpu); qsort(zl,zeros<1000?zeros:1000,8,cmpu);
  { static const u64 L[14]={23,31,71,191,271,391,503,943,1591,2351,2791,4791,8863,9983}; u64 chk[200]; int nc=0; for(int i=0;i<14;i++) chk[nc++]=L[i]; u64 mm[3]={1,7,79}; for(int j=0;j<3;j++) for(u64 q=mm[j];q<=N;q*=4) chk[nc++]=q;
    for(int i=0;i<nc;i++){ int f=0; for(u64 j=0;j<no;j++) if(ol[j]==chk[i]) f=1; if(!f){ missing++; printf("  listed but a(n)!=1: %llu\n",(unsigned long long)chk[i]); } } }
  printf("(i) n<=%llu: zeros=%llu:",(unsigned long long)N,(unsigned long long)zeros); for(u64 i=0;i<zeros&&i<30;i++) printf(" %llu",(unsigned long long)zl[i]);
  printf("\n(i) a(n)=1 count=%llu, off the list=%llu, listed with a(n)!=1=%llu; off the list:",(unsigned long long)ones,(unsigned long long)bad,(unsigned long long)missing);
  for(u64 j=0;j<no;j++) if(!good(ol[j])) printf(" %llu",(unsigned long long)ol[j]); printf("\n"); fflush(stdout); free(C);
  // ---- (ii)
  static const u64 AB[6][2]={{1,1},{1,15},{1,20},{1,36},{1,60},{9,260}};
  u64 W=N2/64+2; u64 *B=malloc(8*W); u64 xm2=isqrt64(N2);
  for(int t=0;t<6;t++) for(int var=0;var<2;var++){ // var 0: w>0 (z>=0); var 1: z>0 (w>=0)
    u64 a=AB[t][0], b=AB[t][1]; memset(B,0,8*W);
    #pragma omp parallel for schedule(dynamic,1)
    for(u64 x=0;x<=xm2;x++){ u64 ax4=a*x*x*x*x; for(u64 y=0;x*x+y*y<=N2;y++){ u64 base=x*x+y*y, by3=b*y*y*y; u64 z0=var?1:0; u64 E=ax4+by3*z0;
        for(u64 z=z0;base+z*z<=N2;z++,E+=by3) if(issq(E)){ u64 m=base+z*z; __atomic_fetch_or(&B[m>>6],1ULL<<(m&63),__ATOMIC_RELAXED);} } }
    u64 fails=0; u64 *fl=malloc(8*1000);
    #pragma omp parallel for schedule(dynamic,65536)
    for(u64 n=1;n<=N2;n++){ int f=0; for(u64 w=var?0:1;w*w<=n;w++){ u64 m=n-w*w; if((B[m>>6]>>(m&63))&1){f=1;break;} } if(!f){ u64 i=__atomic_fetch_add(&fails,1,__ATOMIC_RELAXED); if(i<1000) fl[i]=n; } }
    qsort(fl,fails<1000?fails:1000,8,cmpu);
    printf("(ii) (a,b)=(%llu,%llu) %s: n<=%llu fails=%llu:",(unsigned long long)a,(unsigned long long)b,var?"z>0":"w>0",(unsigned long long)N2,(unsigned long long)fails); for(u64 i=0;i<fails&&i<30;i++) printf(" %llu",(unsigned long long)fl[i]); printf("\n"); fflush(stdout); free(fl); }
  return 0; }
