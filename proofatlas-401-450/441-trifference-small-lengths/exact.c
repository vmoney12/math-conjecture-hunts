// Exact search: given fixed set F (file) and pool (stdin), find a subset S of the pool with F+S trifferent and |S| > lb.
// usage: exact Ffile lb nodelimit < pool ; prints "RESULT found|none|limit size nodes" then words of F+S if found
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define MAXM 640
#define W ((MAXM+63)/64)
typedef struct { uint64_t b[W]; } bs;
static int nw; static int m,nf,n; static uint32_t M0[200000],M1[200000],M2[200000]; static char words[200000][40];
static bs A[MAXM]; static bs *T; static long nodes,limit; static int lb,best,bestS[MAXM],cur[MAXM];
static inline int bad(int x,int y,int z){uint32_t a0=(M1[x]&M2[y])|(M2[x]&M1[y]),a1=(M0[x]&M2[y])|(M2[x]&M0[y]),a2=(M0[x]&M1[y])|(M1[x]&M0[y]);return ((M0[z]&a0)|(M1[z]&a1)|(M2[z]&a2))==0;}
static inline int pc(const bs*s){int c=0;for(int i=0;i<nw;i++)c+=__builtin_popcountll(s->b[i]);return c;}
static int aborted=0;
static void expand(bs cand,int depth){
  if(aborted) return; if(++nodes>limit){aborted=1;return;}
  // greedy colouring (clique cover of compat graph = colour classes independent in compat graph)
  int order[MAXM],col[MAXM],no=0; bs U=cand; int c=0;
  while(pc(&U)){ c++; bs Q=U; while(pc(&Q)){ int v=-1; for(int i=0;i<nw;i++) if(Q.b[i]){v=i*64+__builtin_ctzll(Q.b[i]);break;}
      U.b[v>>6]&=~(1ULL<<(v&63)); Q.b[v>>6]&=~(1ULL<<(v&63)); for(int i=0;i<nw;i++) Q.b[i]&=~A[v].b[i]; order[no]=v; col[no]=c; no++; } }
  for(int k=no-1;k>=0;k--){ if(depth+col[k]<=best) return; int v=order[k];
    cur[depth]=v; bs nc; for(int i=0;i<nw;i++) nc.b[i]=cand.b[i]&A[v].b[i];
    for(int d=0;d<depth;d++){ bs*t=&T[(long)cur[d]*m+v]; for(int i=0;i<nw;i++) nc.b[i]&=~t->b[i]; }
    if(depth+1>best){ best=depth+1; memcpy(bestS,cur,sizeof(int)*(depth+1)); if(best>lb){aborted=2;return;} }
    if(pc(&nc)) expand(nc,depth+1); if(aborted) return;
    cand.b[v>>6]&=~(1ULL<<(v&63)); }
}
int main(int argc,char**argv){ lb=atoi(argv[2]); limit=atol(argv[3]);
  int N=0; FILE*ff=fopen(argv[1],"r"); while(fscanf(ff,"%39s",words[N])==1)N++; fclose(ff); nf=N;
  while(N<200000&&scanf("%39s",words[N])==1)N++; m=N-nf; n=strlen(words[0]);
  if(m>MAXM){printf("RESULT toobig %d 0\n",m);return 0;} nw=(m+63)/64; if(nw<1)nw=1;
  for(int w=0;w<N;w++){for(int i=0;i<n;i++){char c=words[w][i]; if(c=='0')M0[w]|=1u<<i; else if(c=='1')M1[w]|=1u<<i; else M2[w]|=1u<<i;}}
  T=calloc((long)m*m,sizeof(bs));
  for(int x=0;x<m;x++) for(int y=x+1;y<m;y++){ int ok=1; for(int f=0;f<nf&&ok;f++) if(bad(f,nf+x,nf+y)) ok=0;
     if(ok){A[x].b[y>>6]|=1ULL<<(y&63);A[y].b[x>>6]|=1ULL<<(x&63);}
     for(int z=y+1;z<m;z++) if(bad(nf+x,nf+y,nf+z)){ T[(long)x*m+y].b[z>>6]|=1ULL<<(z&63);T[(long)y*m+x].b[z>>6]|=1ULL<<(z&63);
        T[(long)x*m+z].b[y>>6]|=1ULL<<(y&63);T[(long)z*m+x].b[y>>6]|=1ULL<<(y&63);T[(long)y*m+z].b[x>>6]|=1ULL<<(x&63);T[(long)z*m+y].b[x>>6]|=1ULL<<(x&63);} }
  bs all; memset(&all,0,sizeof all); for(int v=0;v<m;v++) all.b[v>>6]|=1ULL<<(v&63);
  best=0; expand(all,0);
  const char*st= aborted==2?"found":(aborted==1?"limit":"none");
  printf("RESULT %s %d %ld %d\n",st,best,nodes,m);
  if(aborted==2){ for(int f=0;f<nf;f++) printf("%s\n",words[f]); for(int i=0;i<best;i++) printf("%s\n",words[nf+bestS[i]]); }
  return 0;}
