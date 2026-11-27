// Connected domination polynomial: d_c(G,k) = #connected dominating sets of size k (G connected).
// Reports graphs whose sequence is not unimodal (internal zeros count as breaks), and counts non-log-concave.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
typedef __int128 i128;
static int n; static uint32_t adj[32];
static int parse(const char*s){ n=s[0]-63; memset(adj,0,sizeof adj); int k=0,b=0; const char*p=s+1; int bits=0,val=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bits==0){val=*p++-63;bits=6;} bits--; if((val>>bits)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;} }
  (void)k;(void)b; return n; }
int main(int argc,char**argv){
  char line[256]; long graphs=0,nonuni=0,nonlc=0;
  uint32_t *cov=malloc(sizeof(uint32_t)<<20);
  while(fgets(line,sizeof line,stdin)){
    line[strcspn(line,"\r\n")]=0; if(!line[0]) continue;
    parse(line); graphs++;
    uint32_t full=(n==32)?0xffffffffu:((1u<<n)-1);
    long d[33]; memset(d,0,sizeof d);
    cov[0]=0;
    for(uint32_t S=1;S<=full;S++){
      int v=__builtin_ctz(S); cov[S]=cov[S&(S-1)]|adj[v]|(1u<<v);
      if(cov[S]!=full) continue;
      // connectivity of G[S]
      uint32_t R=1u<<v, fr=R;
      while(fr){ uint32_t nx=0; uint32_t f=fr; while(f){int u=__builtin_ctz(f); f&=f-1; nx|=adj[u];} nx&=S&~R; R|=nx; fr=nx; }
      if(R==S) d[__builtin_popcount(S)]++;
    }
    int lo=0; while(lo<=n && !d[lo]) lo++; int hi=n; while(hi>=0 && !d[hi]) hi--;
    int ok=1, down=0;
    for(int k=lo+1;k<=hi;k++){ if(d[k]<d[k-1]) down=1; else if(d[k]>d[k-1] && down){ok=0;break;} if(d[k]==0){ok=0;break;} }
    int lc=1; for(int k=lo+1;k<hi;k++) if((i128)d[k]*d[k] < (i128)d[k-1]*d[k+1]) {lc=0;break;}
    if(!lc) nonlc++;
    if(!ok){ nonuni++; printf("%s NONUNIMODAL |",line); for(int k=0;k<=n;k++) printf(" %ld",d[k]); printf("\n"); fflush(stdout); }
    else if(argc>1 && !lc){ printf("%s NONLC |",line); for(int k=0;k<=n;k++) printf(" %ld",d[k]); printf("\n"); }
  }
  fprintf(stderr,"graphs=%ld nonunimodal=%ld nonlogconcave=%ld\n",graphs,nonuni,nonlc);
  return 0;
}
