// For every connected graph (graph6 on stdin), group by diameter d: max W over all graphs, how many attain it, how many of those are trees, and max W over trees.
#include <stdio.h>
#include <string.h>
#define MX 64
typedef long long ll;
int n,adj[MX][MX];
int main(){ char line[4096]; ll best[MX],bt[MX],cnt[MX],ctree[MX],tot[MX]; char wit[MX][200]; for(int i=0;i<MX;i++){best[i]=bt[i]=-1;cnt[i]=ctree[i]=tot[i]=0;wit[i][0]=0;}
 int nn=0;
 while(fgets(line,4096,stdin)){ line[strcspn(line,"\n")]=0; char*s=line; n=s[0]-63; nn=n; memset(adj,0,sizeof adj); int k=0,m=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int byte=1+k/6,bit=5-k%6; if((s[byte]-63)>>bit&1){adj[i][j]=adj[j][i]=1;m++;} k++; }
  ll W=0; int diam=0;
  for(int a=0;a<n;a++){ int D[MX],q[MX],h=0,t=0; for(int i=0;i<n;i++)D[i]=-1; D[a]=0;q[t++]=a; while(h<t){int x=q[h++]; for(int y=0;y<n;y++) if(adj[x][y]&&D[y]<0){D[y]=D[x]+1;q[t++]=y;}}
   for(int b=a+1;b<n;b++){ W+=D[b]; if(D[b]>diam)diam=D[b]; } }
  tot[diam]++;
  int tree=(m==n-1);
  if(W>best[diam]){best[diam]=W;cnt[diam]=0;ctree[diam]=0;strcpy(wit[diam],line);}
  if(W==best[diam]){cnt[diam]++; if(tree)ctree[diam]++;}
  if(tree&&W>bt[diam]) bt[diam]=W;
 }
 for(int d=1;d<MX;d++) if(tot[d]) printf("n %d d %d graphs %lld maxW %lld attained %lld of which trees %lld | max over trees %lld | e.g. %s\n",nn,d,tot[d],best[d],cnt[d],ctree[d],bt[d],wit[d]);
}
