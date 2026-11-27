// A262959 (Sun 2015): positive n NOT of the form x^4 + y^2 + z(z+1)/2, x,y>=0, z>0.
// Conj (i): every term is 3, 4, 5 or 9 mod 10.  (ii): a(n+1)-a(n) > 4.   usage ./t N
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
typedef uint64_t u64;
static u64 *Q;
static inline u64 get64(const u64*b,u64 pos){u64 i=pos>>6,o=pos&63; return o? (b[i]>>o)|(b[i+1]<<(64-o)) : b[i];}
int main(int argc,char**argv){
  u64 N=strtoull(argv[1],0,10); u64 W=N/64+4; Q=calloc(W+2,8);
  // Q = {y^2 + T(z) : y>=0, z>=1}, stored with offset 0 (bit m)
  u64 ym=(u64)sqrtl((long double)N)+1;
  #pragma omp parallel for schedule(dynamic,64)
  for(u64 y=0;y<=ym;y++){ u64 s=y*y; if(s>N) continue; for(u64 z=1;;z++){ u64 m=s+z*(z+1)/2; if(m>N) break; __atomic_fetch_or(&Q[m>>6],1ULL<<(m&63),__ATOMIC_RELAXED);} }
  u64 nx=0; u64 x4[2000]; for(u64 x=0;x*x*x*x<=N;x++) x4[nx++]=x*x*x*x;
  printf("N=%llu Q built, fourth powers=%llu\n",(unsigned long long)N,(unsigned long long)nx); fflush(stdout);
  // padding: we need get64(Q, n - x^4) for n in word; handle the first words directly
  u64 nw=N/64+1; u64 cap=1<<24; u64 *terms=malloc(8*cap); u64 nt=0;
  // small n directly
  for(u64 n=1;n<128&&n<=N;n++){ int f=0; for(u64 i=0;i<nx&&x4[i]<=n;i++){ u64 m=n-x4[i]; if((Q[m>>6]>>(m&63))&1){f=1;break;} } if(!f) terms[nt++]=n; }
  u64 maxk=0;
  #pragma omp parallel for schedule(dynamic,4096) reduction(max:maxk)
  for(u64 w=2;w<nw;w++){ u64 B=w*64; u64 rem=~0ULL; if(B+63>N) rem=(~0ULL)>>(63-(N-B)); u64 k;
    for(k=0;k<nx&&rem;k++){ if(x4[k]>B){ // positions B+j-x4 negative for some j: handle bitwise
          for(int j=0;j<64;j++) if((rem>>j)&1){ u64 n=B+j; if(x4[k]<=n){ u64 m=n-x4[k]; if((Q[m>>6]>>(m&63))&1) rem&=~(1ULL<<j);} } }
        else rem&=~get64(Q,B-x4[k]); }
    if(k>maxk) maxk=k;
    while(rem){ int b=__builtin_ctzll(rem); rem&=rem-1; u64 n=B+b; u64 i=__atomic_fetch_add(&nt,1,__ATOMIC_RELAXED); if(i<cap) terms[i]=n; } }
  // sort
  int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y;}
  if(nt>cap){printf("too many terms\n"); return 1;}
  qsort(terms,nt,8,cmp);
  printf("terms<=%llu: %llu; first 50:",(unsigned long long)N,(unsigned long long)nt); for(u64 i=0;i<nt&&i<50;i++) printf(" %llu",(unsigned long long)terms[i]); printf("\n");
  if(nt>=139) printf("a(138)=%llu a(139)=%llu\n",(unsigned long long)terms[137],(unsigned long long)terms[138]);
  u64 badmod=0, badgap=0, mingap=~0ULL;
  for(u64 i=0;i<nt;i++){ u64 r=terms[i]%10; if(!(r==3||r==4||r==5||r==9)){ if(badmod<30) printf("  (i) FAIL term %llu (n=%llu) mod 10 = %llu\n",(unsigned long long)terms[i],(unsigned long long)(i+1),(unsigned long long)r); badmod++; }
    if(i){ u64 g=terms[i]-terms[i-1]; if(g<mingap) mingap=g; if(g<=4){ if(badgap<30) printf("  (ii) FAIL a(%llu)-a(%llu) = %llu - %llu = %llu\n",(unsigned long long)(i+1),(unsigned long long)i,(unsigned long long)terms[i],(unsigned long long)terms[i-1],(unsigned long long)g); badgap++; } } }
  printf("(i) failures=%llu  (ii) failures=%llu  min gap=%llu  largest term=%llu  max x shifts=%llu\n",(unsigned long long)badmod,(unsigned long long)badgap,(unsigned long long)mingap,(unsigned long long)(nt?terms[nt-1]:0),(unsigned long long)maxk);
  printf("last 20:"); for(u64 i=(nt>20?nt-20:0);i<nt;i++) printf(" %llu",(unsigned long long)terms[i]); printf("\n");
  return 0; }
