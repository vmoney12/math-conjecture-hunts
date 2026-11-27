// A275298 (Sun 2016): a(n) = #{(w,x,y,z) >= 0 : n = w^3 + x^2 + y^2 + z^2, x - w a square, y <= z > w}.
// Conj: a(n) > 0 for all n > 0, and a(n) = 1 only for n = 1,3,4,7,8,12,16,23,24,40,47,71,167,311,599.   usage ./t N
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef uint64_t u64; typedef int64_t i64;
static unsigned char *C; // C[m] = min(2, #{0<=y<=z : y^2+z^2 = m})
static int cmpu(const void*a,const void*b){u64 x=((u64*)a)[0],y=((u64*)b)[0]; return x<y?-1:x>y;}
static inline int Cw(u64 m,u64 w){ // #{y<=z, z>w, y^2+z^2=m}, saturated at 2
  if(m>2*w*w) return C[m];
  int c=0; for(u64 z=w+1;z*z<=m;z++){ u64 r=m-z*z; u64 y=(u64)sqrtl((long double)r); while(y*y>r) y--; while((y+1)*(y+1)<=r) y++; if(y*y==r&&y<=z){c++; if(c==2) break;} } return c; }
int main(int argc,char**argv){
  u64 N=strtoull(argv[1],0,10);
  C=calloc(N+1,1);
  u64 zmax=(u64)sqrtl((long double)N); while(zmax*zmax>N) zmax--; while((zmax+1)*(zmax+1)<=N) zmax++;
  #pragma omp parallel for schedule(dynamic,16)
  for(u64 z=0;z<=zmax;z++) for(u64 y=0;y<=z&&y*y+z*z<=N;y++){ u64 m=y*y+z*z; unsigned char v=__atomic_load_n(&C[m],__ATOMIC_RELAXED); while(v<2 && !__atomic_compare_exchange_n(&C[m],&v,v+1,0,__ATOMIC_RELAXED,__ATOMIC_RELAXED)); }
  // shift pairs (s, w)
  u64 cap=1<<20, ns=0; u64 (*sh)[2]=malloc(sizeof(u64)*2*cap);
  for(u64 w=0;w*w*w<=N;w++) for(u64 t=0;;t++){ u64 x=w+t*t; u64 s=w*w*w+x*x; if(s>N) break; if(ns==cap){cap*=2; sh=realloc(sh,sizeof(u64)*2*cap);} sh[ns][0]=s; sh[ns][1]=w; ns++; }
  qsort(sh,ns,sizeof(u64)*2,cmpu);
  printf("N=%llu shift pairs=%llu\n",(unsigned long long)N,(unsigned long long)ns);
  // exact a(n) for n<=40 by brute force
  printf("a(1..40):"); for(u64 n=1;n<=40;n++){int c=0; for(u64 w=0;w*w*w<=n;w++) for(u64 x=0;w*w*w+x*x<=n;x++){ if(x<w) continue; u64 d=x-w; u64 r=(u64)sqrtl((long double)d); if(r*r!=d) continue; for(u64 z=w+1;w*w*w+x*x+z*z<=n;z++) for(u64 y=0;y<=z;y++) if(w*w*w+x*x+y*y+z*z==n) c++; } printf(" %d",c);} printf("\n"); fflush(stdout);
  u64 zeros=0, ones=0; u64 maxk=0;
  u64 *onel=malloc(8*100000); u64 *zerol=malloc(8*100000);
  #pragma omp parallel for schedule(dynamic,65536) reduction(+:zeros,ones) reduction(max:maxk)
  for(u64 n=1;n<=N;n++){ int c=0; u64 k; for(k=0;k<ns&&sh[k][0]<=n;k++){ c+=Cw(n-sh[k][0],sh[k][1]); if(c>=2) break; }
    if(k>maxk) maxk=k;
    if(c==0){ u64 i; 
      #pragma omp critical
      { i=zeros; zeros++; if(i<100000) zerol[i]=n; } }
    else if(c==1){ u64 i;
      #pragma omp critical
      { i=ones; ones++; if(i<100000) onel[i]=n; } } }
  qsort(onel,ones<100000?ones:100000,8,(int(*)(const void*,const void*))cmpu);
  printf("n<=%llu: zeros=%llu", (unsigned long long)N,(unsigned long long)zeros); for(u64 i=0;i<zeros&&i<50;i++) printf(" %llu",(unsigned long long)zerol[i]); printf("\n");
  printf("n<=%llu: a(n)=1 count=%llu:",(unsigned long long)N,(unsigned long long)ones); for(u64 i=0;i<ones&&i<60;i++) printf(" %llu",(unsigned long long)onel[i]); printf("\nmax shift pairs used=%llu\n",(unsigned long long)maxk);
  return 0; }
