// Total Coloring check: for each graph6 input with Delta >= mind, test for a total coloring with Delta+2 colors.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <stdint.h>
#define MAXV 16
#define MAXT 160
int n; uint32_t A[MAXV];
int N; uint64_t TA[MAXT][3]; // total graph adjacency bitsets (up to 192 elements)
int parse(const char*s){ int nn=s[0]-63; int bit=5; const char*p=s+1; memset(A,0,sizeof A);
  for(int j=1;j<nn;j++) for(int i=0;i<j;i++){ if(bit<0){p++;bit=5;} if(((*p-63)>>bit)&1){A[i]|=1u<<j;A[j]|=1u<<i;} bit--; } return nn; }
static inline void setb(int a,int b){ TA[a][b>>6]|=1ull<<(b&63); TA[b][a>>6]|=1ull<<(a&63); }
static inline int getb(int a,int b){ return (TA[a][b>>6]>>(b&63))&1; }
int col[MAXT], K; long nodes; long NODELIM=1000000; int nb[MAXT][MAXT], nbc[MAXT];
int pick(void){ // DSATUR: uncolored element with most distinct neighbour colours
  int best=-1,bs=-1,bd=-1;
  for(int x=0;x<N;x++) if(col[x]<0){ uint32_t used=0; int d=0; for(int t=0;t<nbc[x];t++){ int y=nb[x][t]; if(col[y]>=0) used|=1u<<col[y]; else d++; }
      int s=__builtin_popcount(used); if(s>bs||(s==bs&&d>bd)){ bs=s; bd=d; best=x; } }
  return best; }
int bt(int left){ if(!left) return 1; if(++nodes>NODELIM) return -1;
  int x=pick(); uint32_t used=0; for(int t=0;t<nbc[x];t++){ int y=nb[x][t]; if(col[y]>=0) used|=1u<<col[y]; }
  int maxc=0; for(int y=0;y<N;y++) if(col[y]+1>maxc) maxc=col[y]+1; // symmetry: allow at most one new colour
  for(int c=0;c<K && c<=maxc;c++) if(!(used>>c&1)){ col[x]=c; int r=bt(left-1); if(r) return r; col[x]=-1; }
  return 0; }

static uint64_t rs=88172645463325252ull; static inline uint64_t xr(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
int verify(void){ for(int x=0;x<N;x++){ if(col[x]<0||col[x]>=K) return 0; for(int t=0;t<nbc[x];t++) if(col[nb[x][t]]==col[x]) return 0; } return 1; }
int tabucol(long maxit,int restarts){ static int gam[MAXT][32]; static long tab[MAXT][32];
  for(int r=0;r<restarts;r++){
    for(int x=0;x<N;x++) col[x]=xr()%K;
    memset(gam,0,sizeof gam); memset(tab,0,sizeof tab);
    int conf=0; for(int x=0;x<N;x++) for(int t=0;t<nbc[x];t++){ int y=nb[x][t]; gam[x][col[y]]++; if(y>x&&col[y]==col[x]) conf++; }
    for(long it=1;it<=maxit && conf>0;it++){
      int bx=-1,bc=-1,bd=1<<30,ties=0;
      for(int x=0;x<N;x++){ if(gam[x][col[x]]==0) continue; for(int c=0;c<K;c++){ if(c==col[x]) continue; int d=gam[x][c]-gam[x][col[x]];
          if(tab[x][c]>it && conf+d>0) continue; if(d<bd){ bd=d; bx=x; bc=c; ties=1; } else if(d==bd){ ties++; if(xr()%ties==0){ bx=x; bc=c; } } } }
      if(bx<0) continue;
      int old=col[bx]; col[bx]=bc; conf+=bd; for(int t=0;t<nbc[bx];t++){ int y=nb[bx][t]; gam[y][old]--; gam[y][bc]++; }
      tab[bx][old]=it+ (long)(0.6*conf) + (long)(xr()%10);
    }
    if(conf==0 && verify()) return 1;
  }
  return -1; }

int main(int argc,char**argv){ int mind=atoi(argv[1]); char line[1024]; long cnt=0, tested=0, fail=0, giveup=0, tabu_ok=0; if(getenv("NODELIM")) NODELIM=atol(getenv("NODELIM"));
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\r\n")]=0; if(!line[0]) continue; n=parse(line); cnt++;
    int D=0; for(int i=0;i<n;i++){ int d=__builtin_popcount(A[i]); if(d>D) D=d; } if(D<mind) continue; tested++;
    // build total graph: vertices 0..n-1, edges n..
    int eu[MAXT],ev[MAXT],ne=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(A[i]>>j&1){ eu[ne]=i; ev[ne]=j; ne++; }
    N=n+ne; memset(TA,0,sizeof TA);
    for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(A[i]>>j&1) setb(i,j);
    for(int e=0;e<ne;e++){ setb(n+e,eu[e]); setb(n+e,ev[e]); for(int f=e+1;f<ne;f++) if(eu[e]==eu[f]||eu[e]==ev[f]||ev[e]==eu[f]||ev[e]==ev[f]) setb(n+e,n+f); }
    for(int x=0;x<N;x++){ nbc[x]=0; for(int y=0;y<N;y++) if(y!=x&&getb(x,y)) nb[x][nbc[x]++]=y; }
    K=D+(getenv("OFF")?atoi(getenv("OFF")):2); for(int x=0;x<N;x++) col[x]=-1; nodes=0; int r=bt(N); if(r>0 && !verify()) { fprintf(stderr,"BUG %s\n",line); exit(1);} if(r<0){ r=tabucol(2000000,5); if(r>0) tabu_ok++; }
    if(r==0){ fail++; printf("NO_TOTAL_COLORING %s D=%d\n",line,D); fflush(stdout); }
    else if(r<0){ giveup++; printf("GAVE_UP %s D=%d\n",line,D); fflush(stdout); }
  }
  fprintf(stderr,"graphs %ld, tested (Delta>=%d) %ld, no (Delta+2)-total-colouring %ld, gave up %ld, settled by tabu search %ld\n",cnt,mind,tested,fail,giveup,tabu_ok); return 0; }
