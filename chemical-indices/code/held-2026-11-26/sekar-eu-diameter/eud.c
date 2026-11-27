// Max (and min) Euler Sombor EU = sum sqrt(x^2+y^2+xy) over connected unicyclic graphs, grouped by diameter.
// Usage: geng -cq n n:n | ./eud
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 32
int n,adj[MAXN][MAXN],deg[MAXN];
int main(){
 double best[MAXN],worst[MAXN]; long cnt[MAXN],nb[MAXN]; char bg[MAXN][64]; int N=0;
 for(int i=0;i<MAXN;i++){best[i]=-1;worst[i]=1e300;cnt[i]=0;nb[i]=0;}
 char line[256];
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;n=line[0]-63;N=n;memset(deg,0,sizeof deg);
  int idx=1,cur=0,k=0; int eu[64],ev[64],me=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==0){cur=line[idx++]-63;k=6;}int b=(cur>>(k-1))&1;k--;if(b){adj[i][deg[i]++]=j;adj[j][deg[j]++]=i;eu[me]=i;ev[me]=j;me++;}}
  int D=0; for(int s=0;s<n;s++){int dist[MAXN];for(int i=0;i<n;i++)dist[i]=-1;int q[MAXN],h=0,t=0;q[t++]=s;dist[s]=0;while(h<t){int u=q[h++];for(int a=0;a<deg[u];a++){int v=adj[u][a];if(dist[v]<0){dist[v]=dist[u]+1;q[t++]=v;}}}for(int i=0;i<n;i++)if(dist[i]>D)D=dist[i];}
  double s=0;for(int e=0;e<me;e++){double x=deg[eu[e]],y=deg[ev[e]];s+=sqrt(x*x+y*y+x*y);}
  cnt[D]++;
  if(s>best[D]+1e-9){best[D]=s;nb[D]=1;strcpy(bg[D],line);} else if(fabs(s-best[D])<=1e-9) nb[D]++;
  if(s<worst[D])worst[D]=s;
 }
 for(int D=0;D<MAXN;D++) if(cnt[D]) printf("n=%d D=%d graphs=%ld EUmax %.10f x%ld %s EUmin %.10f\n",N,D,cnt[D],best[D],nb[D],bg[D],worst[D]);
}
