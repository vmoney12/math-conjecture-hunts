// For connected graphs H (graph6 on stdin) and every root r, with a long path attached at r:
// cost(H,r) = C(s,2) - sum_v d(v,r)  (loss vs a path at the n-linear order),
// apex(H,r) = min |A|, A subset of V-{r}, H-A a tree (connected).
// Reports, per apex k, the minimum cost found and how many (graph,root) pairs reach it; clique K_{k+2} has cost k(k+1)/2.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#define MX 16
static int n; static unsigned adj[MX];
static int g6(char*s){ int i,j,k=0,bit=5; n=s[0]-63; memset(adj,0,sizeof adj); char*p=s+1;
 for(j=1;j<n;j++)for(i=0;i<j;i++){ int x=(p[k]-63)>>bit&1; if(x){adj[i]|=1u<<j;adj[j]|=1u<<i;} if(--bit<0){bit=5;k++;} } return n; }
static int istree(unsigned keep){ // keep = vertex mask
 int cnt=__builtin_popcount(keep), e=0; for(int v=0;v<n;v++) if(keep>>v&1) e+=__builtin_popcount(adj[v]&keep);
 e/=2; if(e!=cnt-1) return 0; unsigned seen=keep&(-keep), fr=seen; while(fr){ unsigned nf=0; for(int v=0;v<n;v++) if(fr>>v&1) nf|=adj[v]; nf&=keep&~seen; seen|=nf; fr=nf; } return seen==keep; }
static int apexle(int r,int k){ // is apex <= k ? search subsets of V-{r} of size <= k
 unsigned all=(1u<<n)-1, avail=all&~(1u<<r);
 for(int t=0;t<=k;t++){ if(t==0){ if(istree(all)) return 1; continue; }
  // enumerate t-subsets of avail via Gosper over positions
  int pos[MX],m=0; for(int v=0;v<n;v++) if(avail>>v&1) pos[m++]=v; if(t>m) break;
  unsigned c=(1u<<t)-1; while(c < (1u<<m)){ unsigned A=0; for(int i=0;i<m;i++) if(c>>i&1) A|=1u<<pos[i];
   if(istree(all&~A)) return 1; unsigned u=c&-c, v=c+u; c=v+(((v^c)/u)>>2); } }
 return 0; }
static int apexof(int r){ for(int k=0;k<n;k++) if(apexle(r,k)) return k; return n; }
long best[MX]; long cnt[MX]; char wit[MX][64]; int wr[MX];
int main(){ char s[256]; for(int k=0;k<MX;k++){best[k]=1L<<40;cnt[k]=0;}
 while(fgets(s,sizeof s,stdin)){ s[strcspn(s,"\n")]=0; g6(s); int m=0; for(int v=0;v<n;v++) m+=__builtin_popcount(adj[v]); m/=2; int cyc=m-n+1;
  for(int r=0;r<n;r++){ int d[MX]; for(int v=0;v<n;v++) d[v]=-1; d[r]=0; int q[MX],h=0,t=0; q[t++]=r; while(h<t){int v=q[h++]; for(int u=0;u<n;u++) if((adj[v]>>u&1)&&d[u]<0){d[u]=d[v]+1;q[t++]=u;}}
   long D=0; for(int v=0;v<n;v++) D+=d[v]; long cost=(long)n*(n-1)/2-D;
   // interesting only if apex k has cost <= best[k]; quick filter: apex <= cyc
   int k=apexof(r); (void)cyc;
   if(cost<best[k]){best[k]=cost;cnt[k]=0;strcpy(wit[k],s);wr[k]=r;} if(cost==best[k]) cnt[k]++; } }
 for(int k=0;k<MX;k++) if(cnt[k]) printf("apex %d mincost %ld (clique %d) pairs %ld e.g. %s root %d\n",k,best[k],k*(k+1)/2,cnt[k],wit[k],wr[k]);
}
