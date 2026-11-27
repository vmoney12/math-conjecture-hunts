// For each tree (graph6 on stdin), compute diameter and edge degree-pair multiset; keep, per (n,d), unique multisets.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n,adj[64][64],deg[64];
int bfs(int s,int*far){int dist[64],q[64],h=0,t=0;for(int i=0;i<n;i++)dist[i]=-1;dist[s]=0;q[t++]=s;int best=s;while(h<t){int u=q[h++];if(dist[u]>dist[best])best=u;for(int k=0;k<deg[u];k++){int v=adj[u][k];if(dist[v]<0){dist[v]=dist[u]+1;q[t++]=v;}}}*far=best;return dist[best];}
int main(){char line[4096];
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&(line[L-1]=='\n'))line[--L]=0;n=line[0]-63;memset(deg,0,sizeof deg);
  int bit=0,idx=1,cur=0,nb=0;int eu[64],ev[64],m=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(nb==0){cur=line[idx++]-63;nb=6;}int b=(cur>>(nb-1))&1;nb--;if(b){adj[i][deg[i]++]=j;adj[j][deg[j]++]=i;eu[m]=i;ev[m]=j;m++;}}
  int a,bb;bfs(0,&a);int d=bfs(a,&bb);
  // output: d then sorted pairs
  int pr[64];for(int e=0;e<m;e++){int x=deg[eu[e]],y=deg[ev[e]];if(x>y){int t=x;x=y;y=t;}pr[e]=x*100+y;}
  for(int i=1;i<m;i++){int v=pr[i],j=i-1;while(j>=0&&pr[j]>v){pr[j+1]=pr[j];j--;}pr[j+1]=v;}
  printf("%d %d",n,d);for(int e=0;e<m;e++)printf(" %d",pr[e]);printf("\n");}
}
