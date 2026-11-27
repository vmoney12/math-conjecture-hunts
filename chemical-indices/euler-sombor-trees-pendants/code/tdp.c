/* exact min EUS over trees with p internal vertices and k leaves, all k up to KMAX,
   by enumerating internal trees T' (graph6 on stdin) and tree DP over degrees.
   output: p k min internal-degree-vector(of argmin) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define INF 1e300
int P,SM; /* SM = max total degree sum */
int adj[32][32],tdeg[32],par[32],order[32];
double *dp[32]; /* dp[v][d*(SM+1)+s] */
int *chD[32]; /* argmin bookkeeping skipped; we reconstruct degree vector via separate pass */
static inline double f(double a,double b){return sqrt(a*a+b*b+a*b);}
double best[4096]; char bestg[4096][64]; int bestdeg[4096][32];
int main(int argc,char**argv){ P=atoi(argv[1]); int KMAX=atoi(argv[2]); SM=KMAX+2*(P-1);
 for(int i=0;i<=KMAX;i++){best[i]=INF;}
 char s[256];
 double *tmp=malloc(sizeof(double)*(SM+1)*(SM+1)), *g=malloc(sizeof(double)*(SM+1)*(SM+1));
 for(int v=0;v<P;v++) dp[v]=malloc(sizeof(double)*(SM+1)*(SM+1));
 while(fgets(s,256,stdin)){ int n=s[0]-63; memset(adj,0,sizeof adj); memset(tdeg,0,sizeof tdeg);
  int k=0,val=0; char*q=s+1; for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(k==0){val=*q++-63;k=6;} k--; if((val>>k)&1){adj[i][j]=adj[j][i]=1;tdeg[i]++;tdeg[j]++;} }
  /* BFS order from 0 */
  int head=0,tail=0; int seen[32]={0}; order[tail++]=0; seen[0]=1; par[0]=-1;
  while(head<tail){int u=order[head++]; for(int w=0;w<n;w++) if(adj[u][w]&&!seen[w]){seen[w]=1;par[w]=u;order[tail++]=w;}}
  for(int idx=n-1;idx>=0;idx--){ int v=order[idx]; double*D=dp[v];
    for(int i=0;i<(SM+1)*(SM+1);i++) D[i]=INF;
    int dmin = tdeg[v]>2?tdeg[v]:2; if(n==1) dmin=2;
    for(int d=dmin; d<=SM; d++) D[d*(SM+1)+d]=(d-tdeg[v])*f(1,d);
    for(int c=0;c<n;c++) if(adj[v][c] && par[c]==v){ double*C=dp[c];
      /* g[d][sc] = min_dc C[dc][sc]+f(d,dc) */
      for(int d=dmin;d<=SM;d++) for(int sc=0;sc<=SM;sc++){ double m=INF; for(int dc=2;dc<=sc;dc++){ double x=C[dc*(SM+1)+sc]; if(x<INF){ x+=f(d,dc); if(x<m)m=x;} } g[d*(SM+1)+sc]=m; }
      for(int i=0;i<(SM+1)*(SM+1);i++) tmp[i]=INF;
      for(int d=dmin;d<=SM;d++) for(int s1=d;s1<=SM;s1++){ double a=D[d*(SM+1)+s1]; if(a>=INF) continue; for(int sc=2; s1+sc<=SM; sc++){ double b=g[d*(SM+1)+sc]; if(b>=INF) continue; double x=a+b; if(x<tmp[d*(SM+1)+s1+sc]) tmp[d*(SM+1)+s1+sc]=x; } }
      memcpy(D,tmp,sizeof(double)*(SM+1)*(SM+1)); }
  }
  for(int S=0;S<=SM;S++){ int kk=S-2*(n-1); if(kk<0||kk>KMAX) continue; double m=INF; for(int d=2;d<=SM;d++){double x=dp[0][d*(SM+1)+S]; if(x<m)m=x;} if(m<best[kk]-1e-9){best[kk]=m; s[strcspn(s,"\n")]=0; strcpy(bestg[kk],s);} }
 }
 for(int kk=2;kk<=KMAX;kk++) if(best[kk]<INF) printf("p %d k %d n %d min %.10f T %s\n",P,kk,P+kk,best[kk],bestg[kk]);
}
