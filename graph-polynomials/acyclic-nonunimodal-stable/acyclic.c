// Acyclic polynomial A(G,x): a_i = #{S : |S|=i, G[S] is a forest}. Checks unimodality and log-concavity.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
typedef __int128 i128;
static int n; static uint32_t adj[32];
static void parse(const char*s){ n=s[0]-63; memset(adj,0,sizeof adj); const char*p=s+1; int bits=0,val=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bits==0){val=*p++-63;bits=6;} bits--; if((val>>bits)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;} } }
int main(int argc,char**argv){
  char line[256]; long graphs=0,nonuni=0,nonlc=0; int all=argc>1 && !strcmp(argv[1],"all"); int lcout=argc>1 && !strcmp(argv[1],"lc");
  uint8_t *ec=malloc(1u<<24);
  while(fgets(line,sizeof line,stdin)){
    line[strcspn(line,"\r\n")]=0; if(!line[0]) continue; parse(line); graphs++;
    uint32_t full=(1u<<n)-1; long a[33]; memset(a,0,sizeof a); a[0]=1; ec[0]=0;
    for(uint32_t S=1;S<=full;S++){
      int v=__builtin_ctz(S); uint32_t r=S&(S-1); ec[S]=ec[r]+__builtin_popcount(adj[v]&r);
      int k=__builtin_popcount(S); if(ec[S]>k-1) continue;
      // components of G[S]
      int comp=0; uint32_t left=S;
      while(left){ uint32_t R=left&-left, fr=R; while(fr){ uint32_t nx=0,f=fr; while(f){int u=__builtin_ctz(f); f&=f-1; nx|=adj[u];} nx&=left&~R; R|=nx; fr=nx; } left&=~R; comp++; }
      if(ec[S]==k-comp) a[k]++;
    }
    int hi=n; while(hi>0 && !a[hi]) hi--;
    int ok=1,down=0; for(int k=1;k<=hi;k++){ if(a[k]<a[k-1]) down=1; else if(a[k]>a[k-1]&&down){ok=0;break;} }
    int lc=1; for(int k=1;k<hi;k++) if((i128)a[k]*a[k]<(i128)a[k-1]*a[k+1]){lc=0;break;}
    if(!lc) nonlc++;
    if(!ok) nonuni++;
    if(!ok || all || (lcout && !lc)){ printf("%s%s%s |",line,ok?"":" NONUNIMODAL",lc?"":" NONLC"); for(int k=0;k<=hi;k++) printf(" %ld",a[k]); printf("\n"); fflush(stdout);}
  }
  fprintf(stderr,"graphs=%ld nonunimodal=%ld nonlogconcave=%ld\n",graphs,nonuni,nonlc); return 0; }
