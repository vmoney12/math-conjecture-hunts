// Max ABS over connected graphs (graph6 stdin), grouped by number of cut vertices.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 16
int n,A[MAXN][MAXN],deg[MAXN];
int disc[MAXN],low[MAXN],tim,isc[MAXN];
void dfs(int u,int p){disc[u]=low[u]=++tim;int ch=0;for(int v=0;v<n;v++)if(A[u][v]){if(!disc[v]){ch++;dfs(v,u);if(low[v]<low[u])low[u]=low[v];if(p>=0&&low[v]>=disc[u])isc[u]=1;}else if(v!=p&&disc[v]<low[u])low[u]=disc[v];}if(p<0&&ch>1)isc[u]=1;}
int main(){double best[MAXN];long nb[MAXN],cnt[MAXN];char bg[MAXN][64];int N=0;
 for(int i=0;i<MAXN;i++){best[i]=-1;nb[i]=0;cnt[i]=0;}
 char line[256];
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;n=line[0]-63;N=n;memset(A,0,sizeof A);memset(deg,0,sizeof deg);
  int idx=1,cur=0,k=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==0){cur=line[idx++]-63;k=6;}int b=(cur>>(k-1))&1;k--;if(b){A[i][j]=A[j][i]=1;deg[i]++;deg[j]++;}}
  memset(disc,0,sizeof disc);memset(isc,0,sizeof isc);tim=0;dfs(0,-1);int p=0;for(int i=0;i<n;i++)p+=isc[i];
  double s=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++)if(A[i][j]){double t=deg[i]+deg[j];s+=sqrt((t-2)/t);}
  cnt[p]++;
  if(s>best[p]+1e-9){best[p]=s;nb[p]=1;strcpy(bg[p],line);}else if(fabs(s-best[p])<=1e-9)nb[p]++;
 }
 for(int p=0;p<MAXN;p++)if(cnt[p])printf("n=%d p=%d graphs=%ld ABSmax %.10f x%ld %s\n",N,p,cnt[p],best[p],nb[p],bg[p]);
}
