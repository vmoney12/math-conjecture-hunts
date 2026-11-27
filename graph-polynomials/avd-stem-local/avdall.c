// Reformulation: attaching a leaf w at v gives D_v(G,x)=(1+x)D_v(G-w,x), so avd_v(G)=avd_v(G-w)+1/2, and
// Conj 6.1 for n>=3 is equivalent to: every graph H (n vertices, no isolated vertices) and every vertex v has
// avd_v(H) <= (2n+1)/3. This checks that for every vertex of every connected graph read (graph6).
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#define MAXN 16
static uint32_t cov[1<<MAXN];
int main(){
  char line[256]; long long graphs=0, viol=0, eq=0; double best=-9; char bestg[256]=""; int bestv=-1;
  while(fgets(line,sizeof line,stdin)){
    int len=strlen(line); while(len&&(line[len-1]=='\n'||line[len-1]=='\r')) line[--len]=0;
    int n=line[0]-63; if(n<2||n>MAXN) continue; graphs++;
    uint32_t adj[MAXN]={0}; int bit=5,p=1;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit<0){p++;bit=5;} if(((line[p]-63)>>bit)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;} bit--; }
    uint32_t full=(1u<<n)-1; long long cnt[MAXN]={0}, sum[MAXN]={0}; cov[0]=0;
    for(uint32_t S=1;S<=full;S++){ int b=__builtin_ctz(S); cov[S]=cov[S&(S-1)]|adj[b]|(1u<<b);
      if(cov[S]==full){ int s=__builtin_popcount(S); uint32_t T=S; while(T){int v=__builtin_ctz(T); T&=T-1; cnt[v]++; sum[v]+=s;} } }
    for(int v=0;v<n;v++){
      long long lhs=3*sum[v], rhs=(long long)(2*n+1)*cnt[v];
      if(lhs>rhs){viol++; printf("VIOLATION %s v=%d avd=%lld/%lld n=%d\n",line,v,sum[v],cnt[v],n); fflush(stdout);}
      else if(lhs==rhs) eq++;
      double r=(double)sum[v]/cnt[v]-(2.0*n+1)/3; if(r>best){best=r;strcpy(bestg,line);bestv=v;}
    }
  }
  printf("graphs %lld violations %lld equalities %lld max avd_v-(2n+1)/3 = %.6f at %s v=%d\n",graphs,viol,eq,best,bestg,bestv);
}
