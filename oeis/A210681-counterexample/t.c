// A210681 (Sun 2013). S = {p prime: p-1, p+1 practical}; U = {r practical: r-1, r+1 prime}; T = {x: 6x in U}.
// main: 2n = p+q+r, p,q in S, r in U, n>4 (page: verified to n = 1e7).
// (1a) even m > 10 is a sum of four elements of S; (1b) n >= 3 is s + two triangular numbers (s in S);
// (2a) n > 7 is p + q + x^2, (2b) p + q + x(x+1)/2 (p in S, q in U, x >= 0);
// (3) n >= 3 is a sum of three elements of T; (4) n > 6 is two of S plus one of T; (5) odd m > 11 is 2p + q + r (p,q in S, r in U).
// usage ./t N   (every test to N)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef uint64_t u64; typedef uint32_t u32;
static u64 *ob, *prac; static u32 *pr; static u64 npr, L;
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
static u64 SM; // shift bitmaps cover 0..SM
static u64* newb(u64 n){ return calloc(n/64+4,8); }
// C = union over b in list of (A shifted by c*b), restricted to <= SM
static u64* sumset(const u64*A, const u64*lst, u64 nl, u64 c){ u64 nw=SM/64+1; u64 *C=newb(SM);
  for(u64 i=0;i<nl;i++){ u64 sh=c*lst[i]; if(sh>SM) break; u64 ws=sh>>6, bs=sh&63;
    for(u64 w=0;w+ws<nw;w++){ u64 v=A[w]; if(!v && !(bs && w>0 && A[w-1])) { continue; } u64 x= bs? ((v<<bs)|(w? A[w-1]>>(64-bs):0)) : v; C[w+ws]|=x; } }
  // fix: carry-in for w==0 handled; words beyond SM ignored
  return C; }
static u64* listof(const u64*bm, u64 lim, u64 *n){ u64 c=0; for(u64 i=0;i<=lim;i++) if(getb(bm,i)) c++; u64 *l=malloc(8*(c+1)); c=0; for(u64 i=0;i<=lim;i++) if(getb(bm,i)) l[c++]=i; *n=c; return l; }
typedef int (*eligf)(u64);
static int e_main(u64 m){return m>8&&!(m&1);} static int e_1a(u64 m){return m>10&&!(m&1);} static int e_ge3(u64 m){return m>=3;}
static int e_gt7(u64 m){return m>7;} static int e_gt6(u64 m){return m>6;} static int e_5(u64 m){return m>11&&(m&1);}
// test: every eligible m <= N has a shift s (bit set in Sh, s <= SM) with X[m-s] set.
static void test(const char*name,const u64*X,const u64*Sh,eligf el,u64 N,u64 X1){
  u64 ns=0; u64 *sl=listof(Sh,SM,&ns);
  printf("%s: distinct shifts <= %llu: %llu\n",name,(unsigned long long)SM,(unsigned long long)ns);
  printf("  failures m<=%llu (eligible only):",(unsigned long long)X1); u64 z=0; u64 lastin=0;
  for(u64 m=0;m<=X1;m++){ int f=0; for(u64 k=0;k<ns&&sl[k]<=m;k++) if(getb(X,m-sl[k])){f=1;break;} if(!f){ if(el(m)){z++; printf(" %llu",(unsigned long long)m);} else lastin=m; } }
  printf(" (count %llu); largest ineligible non-representable m: %llu\n",(unsigned long long)z,(unsigned long long)lastin);
  const u64 BL=65536, NW=BL/64; u64 start=X1+1; u64 nblk=(N-start+BL)/BL; u64 maxk=0,fails=0,unres=0;
  #pragma omp parallel for schedule(dynamic,4) reduction(max:maxk) reduction(+:fails,unres)
  for(u64 bi=0;bi<nblk;bi++){ u64 B=start+bi*BL; u64 rem[1024]; u32 idx[1024]; u32 nz=0;
    for(u64 w=0;w<NW;w++){u64 x=0; for(int k=0;k<64;k++){u64 m=B+w*64+k; if(m<=N&&el(m)) x|=1ULL<<k;} rem[w]=x; if(x) idx[nz++]=w;}
    u64 k=0; for(;k<ns&&nz&&sl[k]+64<=B;k++){ u64 s=sl[k]; u32 nn=0;
      for(u32 t=0;t<nz;t++){u32 w=idx[t]; rem[w]&=~get64(X,B+w*64-s); if(rem[w]) idx[nn++]=w;} nz=nn; }
    if(k>maxk) maxk=k;
    for(u32 t=0;t<nz;t++){u32 w=idx[t]; u64 x=rem[w]; while(x){int bb=__builtin_ctzll(x); x&=x-1; u64 m=B+w*64+bb; int f=0;
      for(u64 kk=0;kk<ns&&sl[kk]<=m;kk++) if(getb(X,m-sl[kk])){f=1;break;}
      if(!f){ if(m>SM){unres++;} else fails++;
        #pragma omp critical
        {printf("  %s m=%llu not reached by shifts <= %llu\n",f?"":"UNRESOLVED/FAIL",(unsigned long long)m,(unsigned long long)SM); fflush(stdout);} } } } }
  printf("  DONE m=%llu..%llu fails=%llu unresolved=%llu max_shift_index=%llu (shift %llu)\n",(unsigned long long)start,(unsigned long long)N,(unsigned long long)fails,(unsigned long long)unres,(unsigned long long)maxk,(unsigned long long)(maxk<ns?sl[maxk]:0)); fflush(stdout); free(sl); }
int main(int argc,char**argv){
  u64 N=strtoull(argv[1],0,10); L=N+4;
  u64 M=L+2; u64 nb=M/2+1; u64 W=nb/64+4; ob=calloc(W,8);
  u64 r=(u64)sqrtl((long double)M)+1; unsigned char *sm=calloc(r+1,1); u32 *sp=malloc(sizeof(u32)*(r+1)); u64 ns=0;
  for(u64 i=2;i<=r;i++) if(!sm[i]){ if(i>2) sp[ns++]=i; for(u64 k=i*i;k<=r;k+=i) sm[k]=1; }
  setb(ob,0);
  const u64 SEG=1ULL<<24; u64 nseg=(nb+SEG-1)/SEG;
  #pragma omp parallel for schedule(dynamic,1)
  for(u64 g=0;g<nseg;g++){ u64 b0=g*SEG, b1=b0+SEG; if(b1>nb) b1=nb;
    for(u64 t=0;t<ns;t++){ u64 p=sp[t]; u64 lo=2*b0+1; u64 st=p*p; if(st<lo){ st=((lo+p-1)/p)*p; if(!(st&1)) st+=p; }
      for(u64 v=st;(v>>1)<b1;v+=2*p) ob[(v>>1)>>6]|=1ULL<<((v>>1)&63); } }
  for(u64 i=nb;i<W*64;i++) setb(ob,i);
  u64 PMAX=200000000; if(PMAX>L) PMAX=L; { unsigned char *c=calloc(PMAX+1,1); npr=0; for(u64 i=2;i<=PMAX;i++){ if(!c[i]){ npr++; if(i*i<=PMAX) for(u64 k=i*i;k<=PMAX;k+=i) c[k]=1; } }
    pr=malloc((npr+1)*sizeof(u32)); u64 k=0; for(u64 i=2;i<=PMAX;i++) if(!c[i]) pr[k++]=i; free(c); }
  prac=calloc((L+130)/64+4,8); setb(prac,1); rec(2,1,0,2);
  u64 *Sb=newb(N+64), *Ub=newb(N+64), *Tb=newb(N+64); u64 cS=0,cU=0,cT=0;
  for(u64 i=1;i<=N;i++){ if(isp(i)&&ispr(i-1)&&ispr(i+1)){setb(Sb,i);cS++;} if(ispr(i)&&isp(i-1)&&isp(i+1)){setb(Ub,i);cU++;} }
  for(u64 x=1;6*x<=N+0&&x<=N;x++) if(getb(Ub,6*x)){setb(Tb,x);cT++;}
  printf("N=%llu |S|=%llu |U|=%llu |T|=%llu (T to N/6 only: %s)\n",(unsigned long long)N,(unsigned long long)cS,(unsigned long long)cU,(unsigned long long)cT,"yes");
  // T needs elements up to N: 6x <= 6N; extend T past N/6 by direct tests (6x-1, 6x+1 prime by MR, 6x practical by Stewart)... only small T elements are used as shifts; the X bitmap for (3) needs T up to N.
  SM=4000000; if(SM>N) SM=N;
  u64 nSl,nUl,nTl; u64 *Sl=listof(Sb,SM,&nSl), *Ul=listof(Ub,SM,&nUl), *Tl=listof(Tb,SM,&nTl);
  printf("S first:"); for(int i=0;i<20;i++) printf(" %llu",(unsigned long long)Sl[i]); printf("\nU first:"); for(int i=0;i<20;i++) printf(" %llu",(unsigned long long)Ul[i]); printf("\nT first:"); for(int i=0;i<20;i++) printf(" %llu",(unsigned long long)Tl[i]); printf("\n");
  // exact a(1..40) for main: 2n = p+q+r, p<=q
  printf("A210681 a(1..40):"); for(u64 n=1;n<=40;n++){ int c=0; for(u64 i=0;i<nSl&&Sl[i]<2*n;i++) for(u64 j=i;j<nSl&&Sl[i]+Sl[j]<2*n;j++){ u64 rr=2*n-Sl[i]-Sl[j]; if(getb(Ub,rr)) c++; } printf(" %d",c);} printf("\n"); fflush(stdout);
  u64 X1=200000; if(X1>N) X1=N;
  u64 *one=newb(SM); setb(one,0);
  u64 *Sm=newb(SM); for(u64 i=0;i<nSl;i++) setb(Sm,Sl[i]);
  u64 *Um=newb(SM); for(u64 i=0;i<nUl;i++) setb(Um,Ul[i]);
  u64 *Tm=newb(SM); for(u64 i=0;i<nTl;i++) setb(Tm,Tl[i]);
  { u64 *sh=sumset(Um,Sl,nSl,1); test("main 2n=p+q+r",Sb,sh,e_main,N,X1); free(sh); }
  { u64 *s2=sumset(Sm,Sl,nSl,1); u64 *s3=sumset(s2,Sl,nSl,1); test("(1a) four of S",Sb,s3,e_1a,N,X1); free(s2); free(s3); }
  { u64 ntr=0; u64 *tr=malloc(8*10000); for(u64 k=0;k*(k+1)/2<=SM;k++) tr[ntr++]=k*(k+1)/2; u64 *T1=newb(SM); for(u64 i=0;i<ntr;i++) setb(T1,tr[i]);
    u64 *sh=sumset(T1,tr,ntr,1); test("(1b) s+T_a+T_b",Sb,sh,e_ge3,N,X1); free(sh);
    u64 *sh2=sumset(Um,tr,ntr,1); test("(2b) p+q+x(x+1)/2",Sb,sh2,e_gt7,N,X1); free(sh2); free(T1); free(tr); }
  { u64 nsq=0; u64 *sq=malloc(8*10000); for(u64 k=0;k*k<=SM;k++) sq[nsq++]=k*k; u64 *sh=sumset(Um,sq,nsq,1); test("(2a) p+q+x^2",Sb,sh,e_gt7,N,X1); free(sh); free(sq); }
  { u64 *sh=sumset(Tm,Tl,nTl,1); u64 NT=N/6; test("(3) three of T (to N/6)",Tb,sh,e_ge3,NT,X1<NT?X1:NT); free(sh); }
  { u64 *sh=sumset(Tm,Sl,nSl,1); test("(4) two of S + one of T",Sb,sh,e_gt6,N,X1); free(sh); }
  { u64 *sh=sumset(Um,Sl,nSl,2); test("(5) 2p+q+r",Sb,sh,e_5,N,X1); free(sh); }
  return 0; }
