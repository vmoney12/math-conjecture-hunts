// Power domination polynomial: p(G,i) = #power dominating sets of size i. Flags non-unimodal graphs.
// mode: prints "g6 p0 p1 ... pn" with DUMP=1
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int U; typedef long long ll;
static int n; static U adj[32], cl[32]; static unsigned char pd[1<<16];
static int readg6(char*q){int i,j,x=0;int m=q[0]-63;for(i=0;i<m;i++)adj[i]=0;char*p=q+1;int bit=6;for(j=1;j<m;j++)for(i=0;i<j;i++){if(bit==6){x=(*p++)-63;bit=0;}if(x&(32>>bit)){adj[i]|=1u<<j;adj[j]|=1u<<i;}bit++;}return m;}
static int ispd(U S){ U full=(1u<<n)-1, obs=0; for(U t=S;t;t&=t-1) obs|=cl[__builtin_ctz(t)];
  int ch=1; while(ch && obs!=full){ ch=0; for(U t=obs;t;t&=t-1){ int u=__builtin_ctz(t); U un=adj[u]&~obs; if(un && !(un&(un-1))){ obs|=un; ch=1; } } } return obs==full; }
int main(){ char line[256]; long tot=0, nonuni=0, nonlc=0;
  while(fgets(line,256,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0])continue; n=readg6(line); tot++;
    for(int i=0;i<n;i++) cl[i]=adj[i]|(1u<<i);
    ll c[33]={0}; int N=1<<n; pd[0]= (n==0);
    for(int S=1;S<N;S++){ int inh=0; for(U t=S;t;t&=t-1){ if(pd[S&~(1u<<__builtin_ctz(t))]){inh=1;break;} } pd[S]= inh?1:ispd(S); if(pd[S]) c[__builtin_popcount(S)]++; }
    int d=n; while(d>0&&c[d]==0)d--; int lo=0; while(c[lo]==0)lo++;
    int i=lo; while(i<d && c[i+1]>=c[i]) i++; while(i<d && c[i+1]<=c[i]) i++;
    int uni=(i==d); int lc=1; for(int k=lo+1;k<d;k++) if(c[k]*c[k] < c[k-1]*c[k+1]) lc=0; if(!lc){ nonlc++; if(nonlc<=20){ printf("NONLC %s",line); for(int k=0;k<=n;k++) printf(" %lld",c[k]); printf("\n"); } }
    if(getenv("DUMP")){ printf("%s",line); for(int k=0;k<=n;k++) printf(" %lld",c[k]); printf("\n"); }
    if(!uni){ nonuni++; printf("NONUNI %s",line); for(int k=0;k<=n;k++) printf(" %lld",c[k]); printf("\n"); }
  }
  fprintf(stderr,"total %ld nonunimodal %ld nonLC %ld\n",tot,nonuni,nonlc); return 0; }
