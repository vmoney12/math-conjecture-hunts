// A272332 (Sun 2016): a(n) = #{(w,x,y,z): w>0, x,y,z>=0, n = w^2+x^2+y^2+z^2, 36x^2y+12y^2z+z^2x a square}.
// Conj: a(n)>0 for all n>0 (page: verified to 400000); a(n)=1 only for n = 16^k*m, m in {1,79,591,599,1752,1839,10264}.  usage ./t N
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
typedef uint64_t u64;
static unsigned char *C; static unsigned char q64[64],q63[63],q65[65],q11[11];
static inline int issq(u64 E){ if(!q64[E&63]) return 0; if(!q63[E%63]||!q65[E%65]||!q11[E%11]) return 0;
  u64 r=(u64)sqrtl((long double)E); while(r*r>E) r--; while((r+1)*(r+1)<=E) r++; return r*r==E; }
static int good(u64 n){ while(n%16==0) n/=16; return n==1||n==79||n==591||n==599||n==1752||n==1839||n==10264; }
static int cmpu(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y;}
int main(int argc,char**argv){
  u64 N=strtoull(argv[1],0,10);
  for(u64 i=0;i<64;i++) q64[i*i%64]=1; for(u64 i=0;i<63;i++) q63[i*i%63]=1; for(u64 i=0;i<65;i++) q65[i*i%65]=1; for(u64 i=0;i<11;i++) q11[i*i%11]=1;
  // exact a(1..40)
  printf("a(1..40):"); for(u64 n=1;n<=40;n++){ int c=0; for(u64 w=1;w*w<=n;w++) for(u64 x=0;w*w+x*x<=n;x++) for(u64 y=0;w*w+x*x+y*y<=n;y++){ u64 r=n-w*w-x*x-y*y; u64 z=(u64)sqrtl((long double)r); while(z*z>r) z--; while((z+1)*(z+1)<=r) z++; if(z*z!=r) continue; if(issq(36*x*x*y+12*y*y*z+z*z*x)) c++; } printf(" %d",c);} printf("\n"); fflush(stdout);
  C=calloc(N+1,1); u64 xm=(u64)sqrtl((long double)N); while(xm*xm>N) xm--; while((xm+1)*(xm+1)<=N) xm++;
  u64 valid=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:valid)
  for(u64 x=0;x<=xm;x++){ for(u64 y=0;x*x+y*y<=N;y++){ u64 base=x*x+y*y, A=36*x*x*y, B=12*y*y;
      for(u64 z=0;base+z*z<=N;z++){ u64 E=A+B*z+z*z*x; if(issq(E)){ valid++; u64 m=base+z*z; unsigned char v=__atomic_load_n(&C[m],__ATOMIC_RELAXED); while(v<2 && !__atomic_compare_exchange_n(&C[m],&v,v+1,0,__ATOMIC_RELAXED,__ATOMIC_RELAXED)); } } } }
  printf("N=%llu valid triples=%llu\n",(unsigned long long)N,(unsigned long long)valid); fflush(stdout);
  u64 zeros=0, ones=0, bad=0, maxw=0; u64 *zl=malloc(8*1000), *ol=malloc(8*1000000);
  #pragma omp parallel for schedule(dynamic,65536) reduction(+:bad) reduction(max:maxw)
  for(u64 n=1;n<=N;n++){ int c=0; u64 w; for(w=1;w*w<=n;w++){ c+=C[n-w*w]; if(c>=2) break; } if(w>maxw&&c>=2) maxw=w;
    if(c==0){ u64 i=__atomic_fetch_add(&zeros,1,__ATOMIC_RELAXED); if(i<1000) zl[i]=n; }
    else if(c==1){ if(!good(n)) bad++; u64 i=__atomic_fetch_add(&ones,1,__ATOMIC_RELAXED); if(i<1000000) ol[i]=n; } }
  u64 no=ones<1000000?ones:1000000; qsort(ol,no,8,cmpu); qsort(zl,zeros<1000?zeros:1000,8,cmpu);
  printf("n<=%llu: zeros=%llu",(unsigned long long)N,(unsigned long long)zeros); for(u64 i=0;i<zeros&&i<40;i++) printf(" %llu",(unsigned long long)zl[i]); printf("\n");
  printf("n<=%llu: a(n)=1 count=%llu, not of the form 16^k*m: %llu:",(unsigned long long)N,(unsigned long long)ones,(unsigned long long)bad);
  for(u64 i=0;i<no;i++) if(!good(ol[i])) printf(" %llu",(unsigned long long)ol[i]); printf("\nall ones:"); for(u64 i=0;i<no&&i<80;i++) printf(" %llu",(unsigned long long)ol[i]);
  printf("\nmax w needed=%llu\n",(unsigned long long)maxw); return 0; }
