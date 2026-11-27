// Tester for graphs with n<=64 (graph6). Modes:
//   tcc  : look for a total colouring with Delta+2 colours (OFF env changes offset)
//   reed : look for a proper vertex colouring with ceil((Delta+1+omega)/2) colours
// Search: DSATUR backtracking with node cap, then Tabucol; every colouring verified separately.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <stdint.h>
#define MAXE 2200
int n; uint64_t A[64];
int N, K; int *nb[MAXE]; int nbc[MAXE]; int col[MAXE]; long nodes, NODELIM=100000;
int parse(const char*s){ int nn=s[0]-63; int bit=5; const char*p=s+1; memset(A,0,sizeof A);
  for(int j=1;j<nn;j++) for(int i=0;i<j;i++){ if(bit<0){p++;bit=5;} if(((*p-63)>>bit)&1){A[i]|=1ull<<j;A[j]|=1ull<<i;} bit--; } return nn; }
static uint64_t rs=88172645463325252ull; static inline uint64_t xr(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
int verify(void){ for(int x=0;x<N;x++){ if(col[x]<0||col[x]>=K) return 0; for(int t=0;t<nbc[x];t++) if(col[nb[x][t]]==col[x]) return 0; } return 1; }
int pick(void){ int best=-1,bs=-1,bd=-1; for(int x=0;x<N;x++) if(col[x]<0){ uint64_t used=0; int d=0; for(int t=0;t<nbc[x];t++){ int y=nb[x][t]; if(col[y]>=0) used|=1ull<<col[y]; else d++; }
  int s=__builtin_popcountll(used); if(s>bs||(s==bs&&d>bd)){ bs=s; bd=d; best=x; } } return best; }
int maxcol;
int bt(int left){ if(!left) return 1; if(++nodes>NODELIM) return -1; int x=pick(); uint64_t used=0; for(int t=0;t<nbc[x];t++){ int y=nb[x][t]; if(col[y]>=0) used|=1ull<<col[y]; }
  int mc=maxcol; for(int c=0;c<K && c<=mc;c++) if(!(used>>c&1)){ col[x]=c; int om=maxcol; if(c==maxcol) maxcol++; int r=bt(left-1); if(r) return r; maxcol=om; col[x]=-1; } return 0; }
static int gam[MAXE][64]; static long tab[MAXE][64];
int tabucol(long maxit,int restarts){ for(int r=0;r<restarts;r++){ for(int x=0;x<N;x++) col[x]=xr()%K; memset(gam,0,sizeof(int)*64*N); memset(tab,0,sizeof(long)*64*N);
    int conf=0; for(int x=0;x<N;x++) for(int t=0;t<nbc[x];t++){ int y=nb[x][t]; gam[x][col[y]]++; if(y>x&&col[y]==col[x]) conf++; }
    for(long it=1;it<=maxit&&conf>0;it++){ int bx=-1,bc=-1,bd=1<<30,ties=0;
      for(int x=0;x<N;x++){ if(gam[x][col[x]]==0) continue; for(int c=0;c<K;c++){ if(c==col[x]) continue; int d=gam[x][c]-gam[x][col[x]]; if(tab[x][c]>it&&conf+d>0) continue;
          if(d<bd){bd=d;bx=x;bc=c;ties=1;} else if(d==bd){ ties++; if(xr()%ties==0){bx=x;bc=c;} } } }
      if(bx<0) continue; int old=col[bx]; col[bx]=bc; conf+=bd; for(int t=0;t<nbc[bx];t++){ int y=nb[bx][t]; gam[y][old]--; gam[y][bc]++; } tab[bx][old]=it+(long)(0.6*conf)+(long)(xr()%10); }
    if(conf==0&&verify()) return 1; } return -1; }
int omega_best; void bk(uint64_t R,int rs_,uint64_t P,uint64_t X){ if(!P&&!X){ if(rs_>omega_best) omega_best=rs_; return; } if(rs_+__builtin_popcountll(P)<=omega_best) return;
  int u=__builtin_ctzll(P|X); uint64_t c=P&~A[u]; while(c){ int v=__builtin_ctzll(c); c&=c-1; bk(R|1ull<<v,rs_+1,P&A[v],X&A[v]); P&=~(1ull<<v); X|=1ull<<v; } }
static int store[MAXE*130];
int main(int argc,char**argv){ int tcc=!strcmp(argv[1],"tcc"); int mind=argc>2?atoi(argv[2]):0; if(getenv("NODELIM")) NODELIM=atol(getenv("NODELIM"));
  int off=getenv("OFF")?atoi(getenv("OFF")):2; char line[4096]; long cnt=0,tested=0,fail=0,giveup=0,tabuok=0,tight=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\r\n")]=0; if(!line[0]) continue; n=parse(line); cnt++;
    int D=0; for(int i=0;i<n;i++){ int d=__builtin_popcountll(A[i]); if(d>D) D=d; } if(D<mind) continue;
    int *sp=store;
    if(tcc){ int eu[MAXE],ev[MAXE],ne=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(A[i]>>j&1){ eu[ne]=i; ev[ne]=j; ne++; }
      N=n+ne; if(N>MAXE||D+off>64){ fprintf(stderr,"TOO_BIG %s\n",line); continue; }
      // incidence lists per vertex
      static int inc[64][64]; int ic[64]={0}; for(int e=0;e<ne;e++){ inc[eu[e]][ic[eu[e]]++]=e; inc[ev[e]][ic[ev[e]]++]=e; }
      for(int x=0;x<N;x++){ nb[x]=sp; nbc[x]=0;
        if(x<n){ for(int y=0;y<n;y++) if(A[x]>>y&1) nb[x][nbc[x]++]=y; for(int t=0;t<ic[x];t++) nb[x][nbc[x]++]=n+inc[x][t]; }
        else { int e=x-n, u=eu[e], v=ev[e]; nb[x][nbc[x]++]=u; nb[x][nbc[x]++]=v; for(int t=0;t<ic[u];t++) if(inc[u][t]!=e) nb[x][nbc[x]++]=n+inc[u][t]; for(int t=0;t<ic[v];t++) if(inc[v][t]!=e) nb[x][nbc[x]++]=n+inc[v][t]; }
        sp+=nbc[x]; }
      K=D+off;
    } else { N=n; for(int x=0;x<n;x++){ nb[x]=sp; nbc[x]=0; for(int y=0;y<n;y++) if(A[x]>>y&1) nb[x][nbc[x]++]=y; sp+=nbc[x]; }
      omega_best=0; uint64_t all=(n==64)?~0ull:((1ull<<n)-1); bk(0,0,all,0); int w=omega_best; K=(D+1+w+1)/2-(getenv("REEDOFF")?atoi(getenv("REEDOFF")):0); if(K>64){ continue; } }
    tested++; for(int x=0;x<N;x++) col[x]=-1; nodes=0; maxcol=0; int r=bt(N);
    if(r>0&&!verify()){ fprintf(stderr,"BUG %s\n",line); exit(1); }
    if(r<0){ r=tabucol(2000000,5); if(r>0) tabuok++; }
    if(r==0){ fail++; printf("NO_COLOURING %s D=%d K=%d\n",line,D,K); fflush(stdout); }
    else if(r<0){ giveup++; printf("GAVE_UP %s D=%d K=%d\n",line,D,K); fflush(stdout); }
    else if(!tcc){ // record whether K-1 colours fail quickly (tight Reed instances), cheap check
    }
  }
  fprintf(stderr,"mode %s: graphs %ld, tested %ld, no colouring %ld, gave up %ld, settled by tabu %ld\n",argv[1],cnt,tested,fail,giveup,tabuok); return 0; }
