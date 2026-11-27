// A208246 (Sun 2013): n = p+q, p prime or practical, q-4,q,q+4 practical; conj a(n)>0 for n>8 (page: no range; b-file to 20000).
// Same page: (1) n>3: p+q, p prime/practical, q,q+2 practical; (2) n>12: q-8,q,q+8 practical;
// (3) [n,2n) contains a practical p with p-n triangular; (4) n>1: n = x^2+y (x,y>0) with 2x and 2xy practical.
// usage ./t N N4   (main,(1),(2),(3) to N; (4) to N4)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef uint64_t u64; typedef uint32_t u32;
static u64 *ob, *prac, *Sb; static u32 *pr; static u64 npr, L;
static inline int getb(const u64*b,u64 i){return (b[i>>6]>>(i&63))&1;}
static inline void setb(u64*b,u64 i){b[i>>6]|=1ULL<<(i&63);}
static inline u64 get64(const u64*b,u64 pos){u64 i=pos>>6,o=pos&63; return o? (b[i]>>o)|(b[i+1]<<(64-o)) : b[i];}
static inline int isp(u64 n){ if(n<2) return 0; if(n==2) return 1; if(!(n&1)) return 0; return !getb(ob,n>>1);}
static inline int ispr(u64 n){ return n>=1 && n<=L && getb(prac,n); }
static void rec(u64 m,u64 srest,u64 pi,u64 pp){
  setb(prac,m);
  u64 P=pr[pi]; u64 s=srest*((pp*P-1)/(P-1));
  if(m<=L/P) rec(m*P,srest,pi,pp*P);
  for(u64 j=pi+1;;j++){ if(j>=npr){fprintf(stderr,"short\n");exit(1);} u64 q=pr[j]; if(q>s+1||m>L/q) break; rec(m*q,s,j,q);} }
// Stewart test of m by trial division with primes ascending (pr[] holds primes to PMAX)
static int prac_td(u64 m){ if(m==1) return 1; if(m&1) return 0; u64 sig=1;
  for(u64 j=0;j<npr;j++){ u64 p=pr[j]; if(p>sig+1) return 0; if(p*p>m){ return m<=sig+1; }
    if(m%p==0){ u64 pe=1; while(m%p==0){m/=p; pe*=p;} sig*= (pe*p-1)/(p-1); if(m==1) return 1; } }
  fprintf(stderr,"prac_td short\n"); exit(1); }
static u64 qlist(int d, u64 QM, u64 **out){ u64 *l=malloc(sizeof(u64)*(QM+1)); u64 n=0; for(u64 q=d+1;q<=QM;q++) if(ispr(q-d)&&ispr(q)&&ispr(q+d)) l[n++]=q; *out=l; return n; }
static u64 qlist2(u64 QM, u64 **out){ u64 *l=malloc(sizeof(u64)*(QM+1)); u64 n=0; for(u64 q=1;q<=QM;q++) if(ispr(q)&&ispr(q+2)) l[n++]=q; *out=l; return n; }
static void blocktest(const char*name,u64 *ql,u64 nq,u64 n0,u64 N){ // every n in [n0,N] must have q in ql with n-q in S (n-q>=1)
  const u64 BL=65536, NW=BL/64; u64 nblk=(N-n0+BL)/BL; u64 maxk=0,fails=0,fb=0;
  #pragma omp parallel for schedule(dynamic,8) reduction(max:maxk) reduction(+:fails,fb)
  for(u64 bi=0;bi<nblk;bi++){ u64 B=n0+bi*BL; u64 rem[1024]; u32 idx[1024]; u32 nz=0;
    for(u64 w=0;w<NW;w++){ u64 x=~0ULL; u64 hi=B+w*64+63; if(B+w*64>N) x=0; else if(hi>N) x=(~0ULL)>>(63-(N-B-w*64)); rem[w]=x; if(x) idx[nz++]=w; }
    u64 k=0; for(;k<nq&&nz&&ql[k]+1<=B;k++){ u64 q=ql[k]; u32 nn=0;
      for(u32 t=0;t<nz;t++){u32 w=idx[t]; rem[w]&=~get64(Sb,B+w*64-q); if(rem[w]) idx[nn++]=w;} nz=nn; }
    if(k>maxk) maxk=k;
    for(u32 t=0;t<nz;t++){u32 w=idx[t]; u64 x=rem[w]; while(x){int bb=__builtin_ctzll(x); x&=x-1; u64 n=B+w*64+bb; fb++; int f=0;
      for(u64 j=0;j<nq&&ql[j]<n;j++) if(getb(Sb,n-ql[j])){f=1;break;}
      if(!f){ fails++;
        #pragma omp critical
        {printf("  %s FAIL n=%llu\n",name,(unsigned long long)n); fflush(stdout);} } } } }
  printf("%s: DONE n=%llu..%llu fails=%llu fallback=%llu max_shift_index=%llu (q=%llu)\n",name,(unsigned long long)n0,(unsigned long long)N,(unsigned long long)fails,(unsigned long long)fb,(unsigned long long)maxk,(unsigned long long)(maxk<nq?ql[maxk]:0)); fflush(stdout); }
static void smalltest(const char*name,u64 *ql,u64 nq,u64 X){ printf("%s zeros n<=%llu:",name,(unsigned long long)X); u64 zc=0;
  for(u64 n=1;n<=X;n++){int f=0; for(u64 j=0;j<nq&&ql[j]<n;j++) if(getb(Sb,n-ql[j])){f=1;break;} if(!f){zc++; if(zc<=40) printf(" %llu",(unsigned long long)n);}} printf(" (count %llu)\n",(unsigned long long)zc); }
int main(int argc,char**argv){
  u64 N=strtoull(argv[1],0,10), N4=strtoull(argv[2],0,10); L=2*N+16;
  u64 M=N+2; u64 nb=M/2+1; u64 W=nb/64+4; ob=calloc(W,8);
  u64 r=(u64)sqrtl((long double)M)+1; unsigned char *sm=calloc(r+1,1); u32 *sp=malloc(sizeof(u32)*(r+1)); u64 ns=0;
  for(u64 i=2;i<=r;i++) if(!sm[i]){ if(i>2) sp[ns++]=i; for(u64 k=i*i;k<=r;k+=i) sm[k]=1; }
  setb(ob,0);
  const u64 SEG=1ULL<<24; u64 nseg=(nb+SEG-1)/SEG;
  #pragma omp parallel for schedule(dynamic,1)
  for(u64 g=0;g<nseg;g++){ u64 b0=g*SEG, b1=b0+SEG; if(b1>nb) b1=nb;
    for(u64 t=0;t<ns;t++){ u64 p=sp[t]; u64 lo=2*b0+1; u64 st=p*p; if(st<lo){ st=((lo+p-1)/p)*p; if(!(st&1)) st+=p; }
      for(u64 v=st;(v>>1)<b1;v+=2*p) ob[(v>>1)>>6]|=1ULL<<((v>>1)&63); } }
  for(u64 i=nb;i<W*64;i++) setb(ob,i);
  // primes for DFS / trial division: up to PMAX by a simple sieve
  u64 PMAX=200000000; if(PMAX>N) PMAX=N; { unsigned char *c=calloc(PMAX+1,1); npr=0; for(u64 i=2;i<=PMAX;i++){ if(!c[i]){ npr++; if(i*i<=PMAX) for(u64 k=i*i;k<=PMAX;k+=i) c[k]=1; } }
    pr=malloc((npr+1)*sizeof(u32)); u64 k=0; for(u64 i=2;i<=PMAX;i++) if(!c[i]) pr[k++]=i; free(c); }
  prac=calloc((L+130)/64+4,8); setb(prac,1); rec(2,1,0,2);
  Sb=calloc((N+130)/64+4,8); for(u64 i=1;i<=N+64;i++) if(isp(i)||getb(prac,i)) setb(Sb,i);
  printf("N=%llu sieve, practical bitmap to %llu, S bitmap done (primes for DFS %llu)\n",(unsigned long long)N,(unsigned long long)L,(unsigned long long)npr); fflush(stdout);
  u64 QM=8000000; u64 *q4,*q8,*q2; u64 n4=qlist(4,QM,&q4), n8=qlist(8,QM,&q8), n2=qlist2(QM,&q2);
  printf("A208246 a(1..40):"); for(u64 n=1;n<=40;n++){int c=0; for(u64 j=0;j<n4&&q4[j]<n;j++) if(getb(Sb,n-q4[j])) c++; printf(" %d",c);} printf("\n");
  u64 X=200000; smalltest("main(q-4,q,q+4)",q4,n4,X); smalltest("(1)(q,q+2)",q2,n2,X); smalltest("(2)(q-8,q,q+8)",q8,n8,X); fflush(stdout);
  blocktest("main",q4,n4,X+1,N); blocktest("(1)",q2,n2,X+1,N); blocktest("(2)",q8,n8,X+1,N);
  // (3)
  { u64 fails=0, maxk=0;
    #pragma omp parallel for schedule(dynamic,1<<20) reduction(+:fails) reduction(max:maxk)
    for(u64 n=1;n<=N;n++){ u64 k=0,T=0; int f=0; while(T<n){ if(getb(prac,n+T)){f=1;break;} k++; T+=k; } if(k>maxk&&f) maxk=k;
      if(!f){ fails++;
        #pragma omp critical
        {if(fails<20) printf("  (3) FAIL n=%llu\n",(unsigned long long)n);} } }
    printf("(3): DONE n=1..%llu fails=%llu max k needed=%llu\n",(unsigned long long)N,(unsigned long long)fails,(unsigned long long)maxk); fflush(stdout); }
  // (4)
  { u64 fails=0, maxx=0;
    #pragma omp parallel for schedule(dynamic,4096) reduction(+:fails) reduction(max:maxx)
    for(u64 n=2;n<=N4;n++){ int f=0; u64 x; for(x=1;x*x<n;x++){ if(!ispr(2*x)) continue; if(prac_td(2*x*(n-x*x))){f=1;break;} } if(f&&x>maxx) maxx=x;
      if(!f){ fails++;
        #pragma omp critical
        {if(fails<40) printf("  (4) FAIL n=%llu\n",(unsigned long long)n);} } }
    printf("(4): DONE n=2..%llu fails=%llu max x needed=%llu\n",(unsigned long long)N4,(unsigned long long)fails,(unsigned long long)maxx); fflush(stdout); }
  return 0; }
