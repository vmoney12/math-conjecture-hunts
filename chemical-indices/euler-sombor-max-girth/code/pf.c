/* Checks the two inequalities in the girth >= 7 proof on every graph read (graph6, connected).
   For G of girth g >= 5 on n vertices, s = n - g, U = U(n,g):
   E = N3(G) - N3(U), N3(U) = g(g-5)/2 + s(g-3);  D = sum_e delta(G) - ... ;
   claim (a): G != U  =>  2E >= max(2, s-1)      (proved for g >= 7)
   claim (b): sum delta(U) - sum delta(G) < 0.14575 s + 0.9282   (any connected G with a cycle)
   Also checks EUS(G) = n(n-1) - 2 N3 - sum delta(G). Prints per-girth counts of failures. */
#include <stdio.h>
#include <string.h>
#include <math.h>
#define MAXN 32
static int n, adj[MAXN][MAXN], deg[MAXN];
static double f(double a,double b){return sqrt(a*a+a*b+b*b);}
static double dl(double a,double b){return a+b-f(a,b);}
long cnt[MAXN+1], fa[MAXN+1], fb[MAXN+1], isu[MAXN+1]; double minslack[MAXN+1];
int main(void){
  char s[256]; int i,j,k;
  for(i=0;i<=MAXN;i++) minslack[i]=1e9;
  while(fgets(s,sizeof s,stdin)){
    char *p=s; n=*p++-63; memset(adj,0,sizeof adj); memset(deg,0,sizeof deg);
    int bit=0,x=0; for(j=1;j<n;j++)for(i=0;i<j;i++){ if(bit==0){x=*p++-63;bit=6;} bit--; if((x>>bit)&1){adj[i][j]=adj[j][i]=1;deg[i]++;deg[j]++;} }
    int dist[MAXN][MAXN], g=1000, m=0, mx=0;
    for(i=0;i<n;i++){ m+=deg[i]; if(deg[i]>mx) mx=deg[i]; } m/=2;
    for(int r=0;r<n;r++){ int q[MAXN],par[MAXN],h=0,t=0; for(i=0;i<n;i++){dist[r][i]=-1;par[i]=-1;}
      dist[r][r]=0;q[t++]=r; while(h<t){int u=q[h++]; for(int v=0;v<n;v++) if(adj[u][v]){
        if(dist[r][v]<0){dist[r][v]=dist[r][u]+1;par[v]=u;q[t++]=v;}
        else if(par[u]!=v){int c=dist[r][u]+dist[r][v]+1; if(c<g)g=c;}}}}
    if(g<5||g>MAXN) continue;
    long N3=0; for(i=0;i<n;i++)for(j=i+1;j<n;j++) if(dist[i][j]>=3||dist[i][j]<0) N3++;
    double eus=0,sdG=0; for(i=0;i<n;i++)for(j=i+1;j<n;j++) if(adj[i][j]){eus+=f(deg[i],deg[j]); sdG+=dl(deg[i],deg[j]);}
    if(fabs(eus-(n*(n-1.0)-2.0*N3-sdG))>1e-7){printf("IDENTITY FAIL\n");}
    int S=n-g; long N3U=(long)g*(g-5)/2+(long)S*(g-3); long E=N3-N3U;
    double sdU = (S==0)? g*dl(2,2) : S*dl(S+2,1)+2*dl(S+2,2)+(g-2)*dl(2,2);
    int U = (m==n) && (mx==(S==0?2:S+2));
    cnt[g]++; if(U){isu[g]++; if(E!=0) printf("U with E!=0\n"); continue;}
    long need = (S-1>2)?S-1:2; if(2*E<need) fa[g]++;
    if(sdU-sdG >= 0.14575*S+0.9282) fb[g]++;
    double sl=2*E-(sdU-sdG); if(sl<minslack[g]) minslack[g]=sl; /* = EUS(U)-EUS(G) */
  }
  for(i=5;i<=MAXN;i++) if(cnt[i]) printf("n=%d girth=%d graphs=%ld U=%ld fail(a)=%ld fail(b)=%ld min[EUS(U)-EUS(G)]=%.6f\n",n,i,cnt[i],isu[i],fa[i],fb[i],isu[i]==cnt[i]?0.0:minslack[i]);
  return 0;
}
