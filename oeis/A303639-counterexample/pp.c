// n = A x^2 + B y^2 + t_i + t_j (i <= j), terms t read from a file (one per line, distinct, increasing).
// Usage: ./pp A B termsfile n0 N  -> ZERO lines for n0<=n<=N with no representation.
// first30: counts with x<=y when A==B, i<=j.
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
  u64 A=atoll(v[1]),B=atoll(v[2]); FILE*f=fopen(v[3],"r"); u64 n0=strtoull(v[4],0,10),N=strtoull(v[5],0,10);
  static u64 T[4096]; int nt=0; u64 t; while(fscanf(f,"%llu",&t)==1) T[nt++]=t; fclose(f);
  static u64 Q[1<<20]; int np=0;
  for(int i=0;i<nt;i++) for(int j=i;j<nt;j++) if(T[i]+T[j]<=N) Q[np++]=T[i]+T[j];
  // first30 by brute force over pairs (before dedupe)
  printf("form %llux^2+%lluy^2 + t_i + t_j, terms=%d, n=%llu..%llu, pairs=%d\n",A,B,nt,n0,N,np);
  printf("first30:"); for(u64 n=1;n<=30;n++){ int r=0; for(u64 x=0;A*x*x<=n;x++) for(u64 y=(A==B?x:0);A*x*x+B*y*y<=n;y++) for(int i=0;i<np;i++) if(A*x*x+B*y*y+Q[i]==n) r++; printf(" %d",r);} printf("\n"); fflush(stdout);
  qsort(Q,np,8,cmpu); int k=0; for(int i=0;i<np;i++) if(i==0||Q[i]!=Q[i-1]) Q[k++]=Q[i]; np=k;
  printf("distinct pair sums: %d\n",np); fflush(stdout);
  Bs=calloc(N/64+2,8); if(!Bs){fprintf(stderr,"alloc\n");return 1;}
  u64 xm=(u64)sqrtl((long double)N/A)+1;
  #pragma omp parallel for schedule(dynamic,256)
  for(u64 x=0;x<=xm;x++){ u64 ax=A*x*x; if(ax>N) continue; for(u64 y=0;;y++){ u64 s=ax+B*y*y; if(s>N) break; __atomic_fetch_or(&Bs[s>>6],1ULL<<(s&63),__ATOMIC_RELAXED);} }
  printf("bitset built\n"); fflush(stdout);
  u64 z=0; int most=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:z) reduction(max:most)
  for(u64 blk=n0>>24;blk<=(N>>24);blk++){ u64 lo=blk<<24,hi=lo+(1ULL<<24); if(lo<n0) lo=n0; if(hi>N+1) hi=N+1;
    for(u64 n=lo;n<hi;n++){ int ok=0,i; for(i=0;i<np&&Q[i]<=n;i++) if(GB(n-Q[i])){ok=1;break;}
      if(ok){ if(i+1>most) most=i+1; }
      else { z++;
        #pragma omp critical
        { printf("ZERO n=%llu\n",n); fflush(stdout);} } } }
  printf("DONE zeros=%llu most_pairs_tried=%d\n",z,most);
}
