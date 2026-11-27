// A262945 (Sun 2015): a(n) = #{(x,y): x,y>=0, n - x^4 - 2y^2 is triangular or pentagonal (k(3k-1)/2, k>=0)}.
// Conj: a(n)>0 for all n>=0, and a(n)=1 only for the 55 listed n.   usage ./t N
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
typedef uint64_t u64;
static int cmpu(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y;}
static const u64 L1[55]={0,26,27,32,41,42,50,65,80,97,112,122,130,160,196,227,239,272,322,371,612,647,736,967,995,1007,1106,1127,1205,1237,1240,1262,1637,1657,1757,2912,2987,3062,3107,3524,3647,3902,5387,5587,5657,6047,6107,11462,13427,14717,15002,17132,20462,30082,35750};
static int listed(u64 n){ for(int i=0;i<55;i++) if(L1[i]==n) return 1; return 0; }
int main(int argc,char**argv){
  u64 N=strtoull(argv[1],0,10); unsigned char *D=calloc(N+1,1);
  u64 cap=1<<22, nt=0; u64 *tp=malloc(8*cap);
  for(u64 k=0;k*(k+1)/2<=N;k++) tp[nt++]=k*(k+1)/2;
  for(u64 k=0;k*(3*k-1)/2<=N;k++) tp[nt++]=k*(3*k-1)/2;
  qsort(tp,nt,8,cmpu); { u64 j=0; for(u64 i=0;i<nt;i++) if(i==0||tp[i]!=tp[i-1]) tp[j++]=tp[i]; nt=j; }
  u64 ym=(u64)sqrtl((long double)N/2)+1;
  #pragma omp parallel for schedule(dynamic,16)
  for(u64 y=0;y<=ym;y++){ u64 s=2*y*y; if(s>N) continue; for(u64 j=0;j<nt&&s+tp[j]<=N;j++){ u64 m=s+tp[j]; unsigned char v=__atomic_load_n(&D[m],__ATOMIC_RELAXED); while(v<2 && !__atomic_compare_exchange_n(&D[m],&v,v+1,0,__ATOMIC_RELAXED,__ATOMIC_RELAXED)); } }
  u64 nx=0; u64 x4[2000]; for(u64 x=0;x*x*x*x<=N;x++) x4[nx++]=x*x*x*x;
  printf("N=%llu |TP|=%llu fourth powers=%llu\n",(unsigned long long)N,(unsigned long long)nt,(unsigned long long)nx);
  printf("a(0..40):"); for(u64 n=0;n<=40;n++){ int c=0; for(u64 i=0;i<nx&&x4[i]<=n;i++) for(u64 y=0;x4[i]+2*y*y<=n;y++){ u64 m=n-x4[i]-2*y*y; for(u64 j=0;j<nt&&tp[j]<=m;j++) if(tp[j]==m){c++;break;} } printf(" %d",c);} printf("\n"); fflush(stdout);
  u64 zeros=0, ones=0, bad=0, maxk=0, missing=0; u64 *zl=malloc(8*1000), *ol=malloc(8*100000);
  #pragma omp parallel for schedule(dynamic,65536) reduction(max:maxk) reduction(+:bad)
  for(u64 n=0;n<=N;n++){ int c=0; u64 k; for(k=0;k<nx&&x4[k]<=n;k++){ c+=D[n-x4[k]]; if(c>=2) break; } if(c>=2&&k>maxk) maxk=k;
    if(c==0){ u64 i=__atomic_fetch_add(&zeros,1,__ATOMIC_RELAXED); if(i<1000) zl[i]=n; }
    else if(c==1){ if(!listed(n)) bad++; u64 i=__atomic_fetch_add(&ones,1,__ATOMIC_RELAXED); if(i<100000) ol[i]=n; } }
  qsort(zl,zeros<1000?zeros:1000,8,cmpu); u64 no=ones<100000?ones:100000; qsort(ol,no,8,cmpu);
  for(int i=0;i<55;i++){ int f=0; for(u64 j=0;j<no;j++) if(ol[j]==L1[i]) f=1; if(!f){ missing++; printf("  listed but a(n)!=1: %llu\n",(unsigned long long)L1[i]); } }
  printf("n<=%llu: zeros=%llu:",(unsigned long long)N,(unsigned long long)zeros); for(u64 i=0;i<zeros&&i<40;i++) printf(" %llu",(unsigned long long)zl[i]);
  printf("\na(n)=1 count=%llu, not on Sun's list=%llu, listed but a(n)!=1=%llu\nones not on list:",(unsigned long long)ones,(unsigned long long)bad,(unsigned long long)missing);
  for(u64 i=0;i<no;i++) if(!listed(ol[i])) printf(" %llu",(unsigned long long)ol[i]);
  printf("\nmax x shifts needed=%llu\n",(unsigned long long)maxk); return 0; }
