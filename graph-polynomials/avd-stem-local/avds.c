// Chen-He-Lai-Li (arXiv 2610.11446) Conj 6.1: G without isolated vertices, v an l-stem (l>=1 leaf neighbours):
// avd_v(G) = (sum of |S| over dominating S containing v)/(number of such S) <= (4n+1)/6.
// Reads graph6 (connected graphs suffice, see README). Exact integer comparison 6*sum vs (4n+1)*count.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN 16
static uint32_t cov[1<<MAXN];
int main(int argc,char**argv){
  char line[256]; long long graphs=0, tested=0, viol=0, eq=0, eq_open=0, eq_bad=0;
  double best=-1; char bestg[256]="";
  while(fgets(line,sizeof line,stdin)){
    int len=strlen(line); while(len&&(line[len-1]=='\n'||line[len-1]=='\r')) line[--len]=0;
    int n=line[0]-63; if(n<2||n>MAXN) continue; graphs++;
    uint32_t adj[MAXN]={0}; int k=0, bit=5, p=1;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){
      if(bit<0){p++;bit=5;}
      if(((line[p]-63)>>bit)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}
      bit--; }
    int deg[MAXN], nleaf[MAXN], stemnb_ok[MAXN];
    for(int i=0;i<n;i++) deg[i]=__builtin_popcount(adj[i]);
    int anyiso=0; for(int i=0;i<n;i++) if(!deg[i]) anyiso=1; if(anyiso) continue;
    int any=0;
    for(int i=0;i<n;i++){ nleaf[i]=0; for(int j=0;j<n;j++) if((adj[i]>>j&1)&&deg[j]==1) nleaf[i]++; if(nleaf[i]) any=1; }
    if(!any) continue;
    uint32_t full=(1u<<n)-1; long long cnt[MAXN]={0}, sum[MAXN]={0};
    cov[0]=0;
    for(uint32_t S=1;S<=full;S++){ int b=__builtin_ctz(S); cov[S]=cov[S&(S-1)]|adj[b]|(1u<<b);
      if(cov[S]==full){ int s=__builtin_popcount(S); uint32_t T=S; while(T){int v=__builtin_ctz(T); T&=T-1; cnt[v]++; sum[v]+=s;} } }
    for(int v=0;v<n;v++) if(nleaf[v]>=1){
      tested++;
      long long lhs=6*sum[v], rhs=(long long)(4*n+1)*cnt[v];
      // is every neighbour of v a leaf or a stem? (the case covered by their Theorem 5.2)
      int covered=1; for(int j=0;j<n;j++) if(adj[v]>>j&1) if(!(deg[j]==1||nleaf[j]>0)) covered=0;
      double r=(double)sum[v]/cnt[v] - (4.0*n+1)/6.0;
      if(lhs>rhs){ viol++; printf("VIOLATION %s v=%d l=%d avd=%lld/%lld bound=(4n+1)/6 n=%d covered=%d\n",line,v,nleaf[v],sum[v],cnt[v],n,covered); fflush(stdout);}
      else if(lhs==rhs){ eq++; if(!covered) eq_open++; int sl=1; for(int u=0;u<n;u++) if(!(deg[u]==1||nleaf[u]==1||nleaf[u]==2)) sl=0; if(!(nleaf[v]==1&&sl)){ eq_bad++; printf("EQUALITY NOT CHARACTERISED %s v=%d l=%d starlike=%d\n",line,v,nleaf[v],sl); fflush(stdout);} }
      if(!covered && r>best){best=r; strcpy(bestg,line);}
    }
  }
  printf("graphs %lld stems tested %lld violations %lld equalities %lld (in open case %lld, outside the stated equality case %lld) closest open-case gap %.6f at %s\n",graphs,tested,viol,eq,eq_open,eq_bad,best,bestg);
}
