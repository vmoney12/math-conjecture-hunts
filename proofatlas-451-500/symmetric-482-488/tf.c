// Local search for triangle-free graphs with max degree <= DM that resist K-colouring.
// Score = min conflicts over R tabucol runs of B iterations with K colours (0 = K-colourable found).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
int n, DM, K; uint64_t A[64];
static uint64_t rs; static inline uint64_t xr(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline int deg(int v){ return __builtin_popcountll(A[v]); }
int col[64], gam[64][16]; long tab[64][16];
long lastit; int tabucol(long B){ for(int x=0;x<n;x++) col[x]=xr()%K; memset(gam,0,sizeof gam); memset(tab,0,sizeof tab); int conf=0;
  for(int x=0;x<n;x++){ uint64_t m=A[x]; while(m){ int y=__builtin_ctzll(m); m&=m-1; gam[x][col[y]]++; if(y>x&&col[y]==col[x]) conf++; } }
  int best=conf;
  long it; for(it=1;it<=B&&conf>0;it++){ int bx=-1,bc=-1,bd=1<<30,ties=0;
    for(int x=0;x<n;x++){ if(!gam[x][col[x]]) continue; for(int c=0;c<K;c++){ if(c==col[x]) continue; int d=gam[x][c]-gam[x][col[x]]; if(tab[x][c]>it&&conf+d>=best) continue;
        if(d<bd){bd=d;bx=x;bc=c;ties=1;} else if(d==bd){ ties++; if(xr()%ties==0){bx=x;bc=c;} } } }
    if(bx<0) continue; int old=col[bx]; col[bx]=bc; conf+=bd; uint64_t m=A[bx]; while(m){ int y=__builtin_ctzll(m); m&=m-1; gam[y][old]--; gam[y][bc]++; }
    tab[bx][old]=it+(long)(0.6*conf)+(long)(xr()%10); if(conf<best) best=conf; }
  lastit=(conf==0)?it:B; return best; }
double score(long B,int R){ int s=1<<30; double its=0; for(int r=0;r<R;r++){ int c=tabucol(B); if(c<s) s=c; its+=lastit; } return s*1.0+ its/(R*(double)B); }
int ne(void){ int e=0; for(int i=0;i<n;i++) e+=deg(i); return e/2; }
void out(FILE*f){ fputc(n+63,f); int bit=5,cur=0; for(int j=1;j<n;j++) for(int i=0;i<j;i++){ cur|=((A[i]>>j)&1)<<bit; bit--; if(bit<0){ fputc(cur+63,f); cur=0; bit=5; } } if(bit!=5) fputc(cur+63,f); fputc('\n',f); }
int main(int argc,char**argv){ n=atoi(argv[1]); DM=atoi(argv[2]); K=atoi(argv[3]); long iters=atol(argv[4]); rs=atol(argv[5])*2654435761ull+1; long B=atol(argv[6]); int R=atoi(argv[7]);
  memset(A,0,sizeof A);
  // random greedy triangle-free graph with max degree DM
  for(int t=0;t<200000;t++){ int u=xr()%n,v=xr()%n; if(u==v||(A[u]>>v&1)) continue; if(deg(u)>=DM||deg(v)>=DM) continue; if(A[u]&A[v]) continue; A[u]|=1ull<<v; A[v]|=1ull<<u; }
  double cur=score(B,R); int cure=ne(); double T=0.05; double bestsc=cur;
  for(long it=0;it<iters;it++){ uint64_t S[64]; memcpy(S,A,sizeof A);
    // move: remove 1-2 random edges, then add random allowed edges greedily
    int rem=1+xr()%2; for(int k=0;k<rem;k++){ for(int t=0;t<1000;t++){ int u=xr()%n,v=xr()%n; if(A[u]>>v&1){ A[u]&=~(1ull<<v); A[v]&=~(1ull<<u); break; } } }
    for(int t=0;t<5000;t++){ int u=xr()%n,v=xr()%n; if(u==v||(A[u]>>v&1)) continue; if(deg(u)>=DM||deg(v)>=DM) continue; if(A[u]&A[v]) continue; A[u]|=1ull<<v; A[v]|=1ull<<u; }
    double s=score(B,R); int e=ne();
    double ds=(s-cur)+0.0005*(e-cure);
    if(ds>=0 || exp(ds/T) > (xr()%1000000)/1e6){ cur=s; cure=e; } else memcpy(A,S,sizeof A);
    if(cur>bestsc){ bestsc=cur; if(cur>=1.0||it%200==0) fprintf(stderr,"it %ld new best score %.4f edges %d\n",it,cur,cure); }
    if(cur>=1.0 && (it%50==0)){ printf("SCORE %.4f E=%d ",cur,cure); out(stdout); fflush(stdout); }
    T*=0.9999;
  }
  fprintf(stderr,"done n=%d DM=%d K=%d best %.4f final %.4f edges %d\n",n,DM,K,bestsc,cur,cure); return 0; }
