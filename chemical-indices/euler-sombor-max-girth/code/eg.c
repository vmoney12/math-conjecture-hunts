// Connected graphs (graph6). For each, compute girth (0 if tree), #pendants, EUS. Track min/max EUS per girth and per pendant count.
#include <stdio.h>
#include <string.h>
#include <math.h>
int n,A[32][32],deg[32];
double eu(int x,int y){return sqrt((double)(x*x+y*y+x*y));}
int girth(){int best=99;for(int s=0;s<n;s++){int dist[32],par[32],q[32],h=0,t=0;for(int i=0;i<n;i++)dist[i]=-1;dist[s]=0;par[s]=-1;q[t++]=s;
 while(h<t){int u=q[h++];for(int v=0;v<n;v++)if(A[u][v]){if(dist[v]<0){dist[v]=dist[u]+1;par[v]=u;q[t++]=v;}else if(par[u]!=v){int c=dist[u]+dist[v]+1;if(c<best)best=c;}}}}
 return best==99?0:best;}
int main(){char line[4096];double mng[33],mxg[33],mnp[33],mxp[33];char gmng[33][64],gmxg[33][64],gmnp[33][64],gmxp[33][64];int cg[33],cp2[33];
for(int i=0;i<33;i++){mng[i]=mnp[i]=1e18;mxg[i]=mxp[i]=-1e18;cg[i]=cp2[i]=0;}
while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;n=line[0]-63;memset(A,0,sizeof A);memset(deg,0,sizeof deg);
 int idx=1,cur=0,nb=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(nb==0){cur=line[idx++]-63;nb=6;}int b=(cur>>(nb-1))&1;nb--;if(b){A[i][j]=A[j][i]=1;deg[i]++;deg[j]++;}}
 double s=0;int p=0;for(int i=0;i<n;i++){if(deg[i]==1)p++;for(int j=i+1;j<n;j++)if(A[i][j])s+=eu(deg[i],deg[j]);}
 int g=girth();
 if(g){cg[g]++;if(s<mng[g]-1e-9){mng[g]=s;strcpy(gmng[g],line);} if(s>mxg[g]+1e-9){mxg[g]=s;strcpy(gmxg[g],line);}}
 cp2[p]++;if(s<mnp[p]-1e-9){mnp[p]=s;strcpy(gmnp[p],line);} if(s>mxp[p]+1e-9){mxp[p]=s;strcpy(gmxp[p],line);}
}
for(int g=3;g<=n;g++)if(cg[g])printf("n=%d girth=%d count=%d min=%.10f %s max=%.10f %s\n",n,g,cg[g],mng[g],gmng[g],mxg[g],gmxg[g]);
for(int p=0;p<n;p++)if(cp2[p])printf("n=%d pend=%d count=%d min=%.10f %s max=%.10f %s\n",n,p,cp2[p],mnp[p],gmnp[p],mxp[p],gmxp[p]);}
