// A254629 (Sun 2015): a(n) = #{(x,y,z)>=0 : n = x^2 + y(y+1) + z(4z+1)}. Conj (i): a(n)>0 for all n, a(n)>1 for n>338.
// (ii) n = x^2 + y(y+1) + f(z) for every n>=0, f in {3z^2+z, (7z^2+3z)/2, (9z^2-z)/2, (11z^2-7z)/2, (15z^2-7z)/2, (15z^2-11z)/2}.
// usage ./t N
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
typedef uint64_t u64;
static unsigned char *P;
static int cmpu(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y;}
static u64 fz(int t,u64 z){ switch(t){ case 0: return z*(4*z+1); case 1: return 3*z*z+z; case 2: return (7*z*z+3*z)/2; case 3: return (9*z*z-z)/2; case 4: return (11*z*z-7*z)/2; case 5: return (15*z*z-7*z)/2; default: return (15*z*z-11*z)/2; } }
static const char* fname[7]={"z(4z+1)","3z^2+z","(7z^2+3z)/2","(9z^2-z)/2","(11z^2-7z)/2","(15z^2-7z)/2","(15z^2-11z)/2"};
int main(int argc,char**argv){
  u64 N=strtoull(argv[1],0,10); P=calloc(N+1,1);
  u64 xm=(u64)sqrtl((long double)N)+1;
  #pragma omp parallel for schedule(dynamic,16)
  for(u64 x=0;x<=xm;x++){ if(x*x>N) continue; for(u64 y=0;x*x+y*(y+1)<=N;y++){ u64 m=x*x+y*(y+1); unsigned char v=__atomic_load_n(&P[m],__ATOMIC_RELAXED); while(v<2 && !__atomic_compare_exchange_n(&P[m],&v,v+1,0,__ATOMIC_RELAXED,__ATOMIC_RELAXED)); } }
  printf("N=%llu pair table done\n",(unsigned long long)N);
  printf("a(0..39):"); for(u64 n=0;n<40;n++){ int c=0; for(u64 x=0;x*x<=n;x++) for(u64 y=0;x*x+y*(y+1)<=n;y++) for(u64 z=0;x*x+y*(y+1)+z*(4*z+1)<=n;z++) if(x*x+y*(y+1)+z*(4*z+1)==n) c++; printf(" %d",c);} printf("\n"); fflush(stdout);
  for(int t=0;t<7;t++){
    u64 ns=0; u64 *sh=malloc(8*(4*xm+10)); for(u64 z=0;fz(t,z)<=N;z++) sh[ns++]=fz(t,z); qsort(sh,ns,8,cmpu);
    u64 zeros=0, ones=0, maxk=0; u64 *zl=malloc(8*1000), *ol=malloc(8*1000);
    #pragma omp parallel for schedule(dynamic,65536) reduction(max:maxk)
    for(u64 n=0;n<=N;n++){ int c=0; u64 k; int need=(t==0)?2:1; for(k=0;k<ns&&sh[k]<=n;k++){ c+=P[n-sh[k]]; if(c>=need) break; } if(c>=need&&k>maxk) maxk=k;
      if(c==0){ u64 i=__atomic_fetch_add(&zeros,1,__ATOMIC_RELAXED); if(i<1000) zl[i]=n; }
      else if(t==0&&c==1){ u64 i=__atomic_fetch_add(&ones,1,__ATOMIC_RELAXED); if(i<1000) ol[i]=n; } }
    qsort(zl,zeros<1000?zeros:1000,8,cmpu); qsort(ol,ones<1000?ones:1000,8,cmpu);
    printf("f=%s: n<=%llu zeros=%llu:",fname[t],(unsigned long long)N,(unsigned long long)zeros); for(u64 i=0;i<zeros&&i<30;i++) printf(" %llu",(unsigned long long)zl[i]);
    if(t==0){ printf("; a(n)=1 count=%llu, largest:",(unsigned long long)ones); u64 no=ones<1000?ones:1000; for(u64 i=(no>12?no-12:0);i<no;i++) printf(" %llu",(unsigned long long)ol[i]); u64 above=0; for(u64 i=0;i<no;i++) if(ol[i]>338) above++; printf("; with n>338: %llu",(unsigned long long)above); }
    printf("; max shifts needed=%llu\n",(unsigned long long)maxk); fflush(stdout); free(sh); free(zl); free(ol); }
  return 0; }
