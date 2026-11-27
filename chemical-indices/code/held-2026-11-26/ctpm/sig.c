// Read trees (graph6) on stdin; keep those with max degree <= 4 and a perfect matching;
// print each distinct edge-type count vector m_{ij} (1<=i<=j<=4) once, with one graph6 example.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 64
int n,adj[MAXN][8],deg[MAXN],par[MAXN],ord[MAXN],mt[MAXN];
typedef struct {unsigned long long k; char g[80];} E;
#define HS (1<<22)
E *tab; int used=0;
int main(){
 tab=calloc(HS,sizeof(E)); char line[256]; long tot=0,ok=0;
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;n=line[0]-63;memset(deg,0,sizeof deg);
  int idx=1,cur=0,nb=0,bad=0; static int eu[MAXN],ev[MAXN]; int me=0;
  for(int j=1;j<n&&!bad;j++)for(int i=0;i<j;i++){if(nb==0){cur=line[idx++]-63;nb=6;}int b=(cur>>(nb-1))&1;nb--;if(b){if(deg[i]>=4||deg[j]>=4){bad=1;break;}adj[i][deg[i]++]=j;adj[j][deg[j]++]=i;eu[me]=i;ev[me]=j;me++;}}
  tot++; if(bad||n%2) continue;
  // BFS order from 0
  int h=0,t=0; ord[t++]=0; par[0]=-1; char seen[MAXN]={0}; seen[0]=1;
  while(h<t){int u=ord[h++]; for(int k=0;k<deg[u];k++){int v=adj[u][k]; if(!seen[v]){seen[v]=1;par[v]=u;ord[t++]=v;}}}
  memset(mt,0,sizeof mt); int pm=1;
  for(int q=n-1;q>=0;q--){int v=ord[q]; if(mt[v])continue; int p=par[v]; if(p<0||mt[p]){pm=0;break;} mt[v]=mt[p]=1;}
  if(!pm) continue; ok++;
  int m[5][5]={{0}}; for(int e=0;e<me;e++){int x=deg[eu[e]],y=deg[ev[e]]; if(x>y){int s=x;x=y;y=s;} m[x][y]++;}
  unsigned long long key=0; for(int x=1;x<=4;x++)for(int y=x;y<=4;y++) key=key*64+m[x][y];
  unsigned long long hh=(key*11400714819323198485ull)>>42; 
  while(tab[hh].k && tab[hh].k!=key) hh=(hh+1)&(HS-1);
  if(!tab[hh].k){tab[hh].k=key; strncpy(tab[hh].g,line,79); used++;}
 }
 fprintf(stderr,"trees %ld, chemical with perfect matching %ld, distinct edge-type vectors %d\n",tot,ok,used);
 for(long i=0;i<HS;i++) if(tab[i].k){unsigned long long k=tab[i].k; int v[10]; for(int q=9;q>=0;q--){v[q]=k%64;k/=64;}
   for(int q=0;q<10;q++)printf("%d ",v[q]); printf("%s\n",tab[i].g);}
}
