// Pandey-Ravi (arXiv 2605.24855) Conjecture 3.10: a tree with maximum Wiener index among trees with n vertices and
// diameter d has centre and median sharing a vertex. Also checks their Theorem 3.8 (every vertex of a maximiser lies
// on a path of length d). Input: gentreeg -p parent arrays (root 1, par[1]=0, par[i]<i). Output per diameter d:
// max W, number of maximisers, how many have C and M disjoint, how many have a vertex on no path of length d.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
typedef long long ll;
#define MX 64
int n, par[MX+1];
ll best[MX]; int cnt[MX], badCM[MX], bad38[MX], nst[MX]; char st[MX][8][256]; char badl[MX][4][256]; int nbad[MX];
int adj[MX+1][MX+1], deg[MX+1], D[MX+1][MX+1];
static void analyse(int d, char*line, int *cmOK, int *t38OK){
  memset(deg,0,sizeof deg);
  for(int i=2;i<=n;i++){ int p=par[i]; adj[p][deg[p]++]=i; adj[i][deg[i]++]=p; }
  for(int s=1;s<=n;s++){ int q[MX+1],h=0,t=0; for(int v=1;v<=n;v++)D[s][v]=-1; D[s][s]=0; q[t++]=s;
    while(h<t){int x=q[h++]; for(int k=0;k<deg[x];k++){int y=adj[x][k]; if(D[s][y]<0){D[s][y]=D[s][x]+1;q[t++]=y;}}} }
  int ecc[MX+1]; ll tr[MX+1]; int emin=1<<30; ll tmin=1LL<<60; int dd=0;
  for(int v=1;v<=n;v++){ ecc[v]=0; tr[v]=0; for(int u=1;u<=n;u++){ if(D[v][u]>ecc[v])ecc[v]=D[v][u]; tr[v]+=D[v][u]; }
    if(ecc[v]<emin)emin=ecc[v]; if(tr[v]<tmin)tmin=tr[v]; if(ecc[v]>dd)dd=ecc[v]; }
  if(dd!=d){ fprintf(stderr,"diameter mismatch %d %d\n",dd,d); exit(1); }
  int ok=0; for(int v=1;v<=n;v++) if(ecc[v]==emin && tr[v]==tmin) ok=1;
  *cmOK=ok;
  int all=1;
  for(int v=1;v<=n&&all;v++){ int on=0;
    for(int u=1;u<=n&&!on;u++) for(int w=u+1;w<=n&&!on;w++) if(D[u][w]==d && D[u][v]+D[v][w]==d) on=1;
    if(!on) all=0; }
  *t38OK=all;
}
int main(){ static char buf[1<<12]; long tot=0;
  for(int d=0;d<MX;d++){best[d]=-1;}
  while(fgets(buf,sizeof buf,stdin)){ char*p=buf; n=0; char line[256]; strncpy(line,buf,255); line[255]=0; int L=strlen(line); while(L&&(line[L-1]=='\n'))line[--L]=0;
    while(*p){ while(*p==' ')p++; if(*p<'0'||*p>'9')break; int v=0; while(*p>='0'&&*p<='9'){v=v*10+(*p-'0');p++;} par[++n]=v; }
    if(!n)continue; tot++;
    int sz[MX+1],t1[MX+1],t2[MX+1]; ll W=0; int diam=0;
    for(int i=1;i<=n;i++){sz[i]=1;t1[i]=0;t2[i]=0;}
    for(int i=n;i>=2;i--){ int pp=par[i]; sz[pp]+=sz[i]; W+=(ll)sz[i]*(n-sz[i]);
      int c=t1[i]+1; if(c>t1[pp]){t2[pp]=t1[pp];t1[pp]=c;} else if(c>t2[pp]) t2[pp]=c; }
    for(int i=1;i<=n;i++) if(t1[i]+t2[i]>diam) diam=t1[i]+t2[i];
    int d=diam;
    if(W<best[d]) continue;
    if(W>best[d]){ best[d]=W; cnt[d]=0; badCM[d]=0; bad38[d]=0; nst[d]=0; nbad[d]=0; }
    int cm,t38; analyse(d,line,&cm,&t38);
    cnt[d]++; if(!cm)badCM[d]++; if(!t38)bad38[d]++;
    if(nst[d]<8) strcpy(st[d][nst[d]++],line);
    if((!cm) && nbad[d]<4) strcpy(badl[d][nbad[d]++],line);
  }
  printf("n=%d trees=%ld\n",n,tot);
  for(int d=0;d<MX;d++) if(best[d]>=0){
    printf("d=%d maxW=%lld maximisers=%d centre-median-disjoint=%d not-all-on-diametral-path=%d\n",d,best[d],cnt[d],badCM[d],bad38[d]);
    for(int k=0;k<nst[d];k++) printf("   max: %s\n",st[d][k]);
    for(int k=0;k<nbad[d];k++) printf("   CM-DISJOINT: %s\n",badl[d][k]);
  }
}
