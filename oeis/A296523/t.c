// A296523 (Sun 2017): a(n) = #{(x,y,z,w): x>0, y>=0, 0<=z<=w, n = x^2+y^2+z^2+w^2, 64x^2+65y^2 = q^2 with q practical}.
// Conj (i): a(n)>0 for all n>0; a(n)=1 only for 2^k, 4^k*{3,7}, 4^k*47 (k<=3), 4^k*{15,23,31,39,71} (k<=2), 4^k*{87,111,119,159,191,311} (k<=1).
// usage ./t N
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
typedef uint64_t u64;
static unsigned char *C;
static int cmpu(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y;}
static u64 isq(u64 v){ u64 r=(u64)sqrtl((long double)v); while(r*r>v) r--; while((r+1)*(r+1)<=v) r++; return r; }
static int practical(u64 m){ if(m==1) return 1; if(m&1) return 0; u64 sig=1;
  for(u64 p=2;;p++){ if(p>sig+1) return 0; if(p*p>m) return m<=sig+1; if(m%p==0){ u64 pe=1; while(m%p==0){m/=p;pe*=p;} sig*=(pe*p-1)/(p-1); if(m==1) return 1; } } }
static int listed(u64 n){ int k=0; u64 m=n; while(m%4==0){m/=4;k++;}
  if((n&(n-1))==0) return 1; if(m==3||m==7) return 1; if(m==47&&k<=3) return 1;
  if((m==15||m==23||m==31||m==39||m==71)&&k<=2) return 1;
  if((m==87||m==111||m==119||m==159||m==191||m==311)&&k<=1) return 1; return 0; }
int main(int argc,char**argv){
  u64 N=strtoull(argv[1],0,10); u64 R=isq(N);
  C=calloc(N+1,1);
  #pragma omp parallel for schedule(dynamic,16)
  for(u64 w=0;w<=R;w++) for(u64 z=0;z<=w&&z*z+w*w<=N;z++){ u64 m=z*z+w*w; unsigned char v=__atomic_load_n(&C[m],__ATOMIC_RELAXED); while(v<2 && !__atomic_compare_exchange_n(&C[m],&v,v+1,0,__ATOMIC_RELAXED,__ATOMIC_RELAXED)); }
  // valid pairs (x,y)
  u64 cap=1<<16, np=0; u64 *ps=malloc(8*cap); u64 found=0;
  #pragma omp parallel for schedule(dynamic,16)
  for(u64 x=1;x<=R;x++) for(u64 y=0;x*x+y*y<=N;y++){ u64 v=64*x*x+65*y*y; u64 q=isq(v); if(q*q!=v) continue; if(!practical(q)) continue;
      #pragma omp critical
      { if(np==cap){cap*=2; ps=realloc(ps,8*cap);} ps[np++]=x*x+y*y; } }
  qsort(ps,np,8,cmpu);
  printf("N=%llu valid (x,y) pairs=%llu; smallest s:",(unsigned long long)N,(unsigned long long)np); for(u64 i=0;i<np&&i<12;i++) printf(" %llu",(unsigned long long)ps[i]); printf("\n");
  // exact a(1..40)
  printf("a(1..40):"); for(u64 n=1;n<=40;n++){ int c=0; for(u64 x=1;x*x<=n;x++) for(u64 y=0;x*x+y*y<=n;y++){ u64 v=64*x*x+65*y*y,q=isq(v); if(q*q!=v||!practical(q)) continue; u64 r=n-x*x-y*y; for(u64 z=0;2*z*z<=r;z++){ u64 t=r-z*z, ww=isq(t); if(ww*ww==t&&ww>=z) c++; } } printf(" %d",c);} printf("\n"); fflush(stdout);
  u64 zeros=0, ones=0, bad=0, maxk=0; u64 *zl=malloc(8*1000), *ol=malloc(8*100000);
  #pragma omp parallel for schedule(dynamic,65536) reduction(+:bad) reduction(max:maxk)
  for(u64 n=1;n<=N;n++){ int c=0; u64 k; for(k=0;k<np&&ps[k]<=n;k++){ c+=C[n-ps[k]]; if(c>=2) break; } if(c>=2&&k>maxk) maxk=k;
    if(c==0){ u64 i=__atomic_fetch_add(&zeros,1,__ATOMIC_RELAXED); if(i<1000) zl[i]=n; }
    else if(c==1){ if(!listed(n)) bad++; u64 i=__atomic_fetch_add(&ones,1,__ATOMIC_RELAXED); if(i<100000) ol[i]=n; } }
  u64 no=ones<100000?ones:100000; qsort(ol,no,8,cmpu); qsort(zl,zeros<1000?zeros:1000,8,cmpu);
  printf("n<=%llu: zeros=%llu:",(unsigned long long)N,(unsigned long long)zeros); for(u64 i=0;i<zeros&&i<40;i++) printf(" %llu",(unsigned long long)zl[i]); printf("\n");
  printf("a(n)=1 count=%llu, not on Sun's list=%llu:",(unsigned long long)ones,(unsigned long long)bad); for(u64 i=0;i<no;i++) if(!listed(ol[i])) printf(" %llu",(unsigned long long)ol[i]);
  printf("\nall ones:"); for(u64 i=0;i<no&&i<120;i++) printf(" %llu",(unsigned long long)ol[i]);
  // listed numbers <= N whose a(n) is not 1
  printf("\nlisted n<=N with a(n)!=1:"); for(u64 n=1;n<=N&&n<=100000000;n++) if(listed(n)){ int c=0; for(u64 k=0;k<np&&ps[k]<=n;k++){ c+=C[n-ps[k]]; if(c>=2) break; } if(c!=1) printf(" %llu(a>=%d)",(unsigned long long)n,c); }
  printf("\nmax pairs needed=%llu\n",(unsigned long long)maxk); return 0; }
