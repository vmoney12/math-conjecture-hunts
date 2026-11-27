// R2(G) = W(L(L(G)))/W(G). Input: gentreeg -p parent arrays (mode p) or graph6 (mode g).
// Reports min R2 overall, min among Delta>=4, and trees/graphs with R2 < R2(P_n), exact integer comparisons.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 450
typedef long long ll; typedef __int128 i128;
int n, adj[MX][MX], deg[MX], D[MX][MX], eu[MX*MX/2], ev[MX*MX/2], m;
static int dL[800][800];
int pu[200000], pv[200000];
void apsp(){ for(int s=0;s<n;s++){ int q[MX],h=0,t=0; for(int i=0;i<n;i++)D[s][i]=-1; D[s][s]=0;q[t++]=s;
  while(h<t){int x=q[h++]; for(int y=0;y<n;y++) if(adj[x][y]&&D[s][y]<0){D[s][y]=D[s][x]+1;q[t++]=y;}}}}
int connected(){ for(int i=0;i<n;i++) if(D[0][i]<0) return 0; return 1; }
ll W(){ ll s=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) s+=D[i][j]; return s; }
ll W2(){ m=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(adj[i][j]){eu[m]=i;ev[m]=j;m++;}
  for(int a=0;a<m;a++){ dL[a][a]=0; for(int b=a+1;b<m;b++){ int x=D[eu[a]][eu[b]],y; y=D[eu[a]][ev[b]]; if(y<x)x=y; y=D[ev[a]][eu[b]]; if(y<x)x=y; y=D[ev[a]][ev[b]]; if(y<x)x=y; dL[a][b]=dL[b][a]=x+1; } }
  int N=0; for(int a=0;a<m;a++) for(int b=a+1;b<m;b++) if(dL[a][b]==1){pu[N]=a;pv[N]=b;N++;}
  ll s=0; for(int i=0;i<N;i++){ int a=pu[i],b=pv[i]; for(int j=i+1;j<N;j++){ int c=pu[j],d=pv[j]; int x=dL[a][c],y=dL[a][d]; if(y<x)x=y; y=dL[b][c]; if(y<x)x=y; y=dL[b][d]; if(y<x)x=y; s+=x+1; } }
  return s; }
// compare a/b < c/d
int lt(ll a,ll b,ll c,ll d){ return (i128)a*d < (i128)c*b; }
int main(int argc,char**argv){ int mode=argv[1][0]; char line[4096];
 ll bestN=-1,bestD=1, best4N=-1,best4D=1, cnt=0, beatpath=0, beat4=0; char wit[4096]="",wit4[4096]=""; ll pN=0,pD=1; int nn=0;
 while(fgets(line,4096,stdin)){ line[strcspn(line,"\n")]=0; memset(adj,0,sizeof adj); memset(deg,0,sizeof deg);
  if(mode=='p'){ int par[MX]; n=0; char*p=line,*e; while(1){long x=strtol(p,&e,10); if(e==p)break; par[n++]=(int)x-1; p=e;} for(int i=1;i<n;i++){adj[i][par[i]]=adj[par[i]][i]=1;} }
  else { char*s=line; n=s[0]-63; int k=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int byte=1+k/6, bit=5-k%6; if((s[byte]-63)>>bit&1) adj[i][j]=adj[j][i]=1; k++; } }
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)deg[i]+=adj[i][j];
  if(nn!=n){ nn=n; pN=(ll)(n-3)*(n-2)*(n-1)/6; pD=(ll)(n-1)*n*(n+1)/6; }
  apsp(); if(!connected()) continue; ll w=W(), w2=W2(); cnt++; int md=0; for(int i=0;i<n;i++) if(deg[i]>md) md=deg[i];
  if(argc>2) printf("V %lld %lld %d %s\n",w2,w,n,line);
  if(bestN<0||lt(w2,w,bestN,bestD)){bestN=w2;bestD=w;strcpy(wit,line);}
  if(lt(w2,w,pN,pD)){ beatpath++; if(beatpath<=3) printf("BEATS PATH %s W2 %lld W %lld\n",line,w2,w); }
  if(md>=4){ if(best4N<0||lt(w2,w,best4N,best4D)){best4N=w2;best4D=w;strcpy(wit4,line);} if(lt(w2,w,pN,pD)){beat4++; printf("DELTA4 BEATS PATH %s W2 %lld W %lld\n",line,w2,w);} }
 }
 printf("n %d count %lld path %lld/%lld=%.9f min %lld/%lld=%.9f at %s | beatpath %lld | Delta>=4 min %lld/%lld=%.9f at %s beat %lld\n",nn,cnt,pN,pD,(double)pN/pD,bestN,bestD,(double)bestN/bestD,wit,beatpath,best4N,best4D,best4N>0?(double)best4N/best4D:0.0,wit4,beat4);
}
