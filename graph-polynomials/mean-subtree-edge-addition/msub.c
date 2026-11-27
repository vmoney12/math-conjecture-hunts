/* Mean subtree order of a "blow-up" graph: classes c=0..k-1, class c is a clique of m[c] true twins,
   classes adjacent all-or-nothing. Subtrees on vertex set S: tau(G[S]) =
   prod_c (s_c+d_c)^(s_c-1) * sum_T prod_c s_c^(deg_T(c)-1), T over spanning trees of the class graph on used classes.
   Input per line: k m0..m_{k-1} E a1 b1 ... aE bE   Output: mu(G), and for each non-adjacent class pair the change in mu
   when one edge uv (u in c, v in c') is added.  Usage: ./msub [v] < graphs  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MK 24
#define MN 400
typedef long double LD;
typedef struct { int k; int m[MK]; int adj[MK][MK]; } CG;
static LD binom[MN][MN];
static LD detminor(int n, LD a[MK][MK]) { /* det of n x n */
  LD d=1; for(int i=0;i<n;i++){int p=i; for(int r=i+1;r<n;r++) if(fabsl(a[r][i])>fabsl(a[p][i])) p=r;
    if(a[p][i]==0) return 0; if(p!=i){for(int c=0;c<n;c++){LD t=a[i][c];a[i][c]=a[p][c];a[p][c]=t;} d=-d;}
    d*=a[i][i]; for(int r=i+1;r<n;r++){LD f=a[r][i]/a[i][i]; if(f!=0) for(int c=i;c<n;c++) a[r][c]-=f*a[i][c];}}
  return d; }
static int connected(const CG*g,int mask){ int seen=mask&(-mask), fr=seen;
  while(fr){ int nf=0; for(int c=0;c<g->k;c++) if(fr>>c&1) for(int e=0;e<g->k;e++) if((mask>>e&1)&&!(seen>>e&1)&&g->adj[c][e]) nf|=1<<e; seen|=nf; fr=nf;}
  return seen==mask; }
/* fills N[n] = number of subtrees with n vertices; returns total vertices */
static int subtree_counts(const CG*g, LD *N){
  int n=0; for(int c=0;c<g->k;c++) n+=g->m[c];
  for(int i=0;i<=n;i++) N[i]=0;
  int cl[MK], s[MK]; LD A[MK][MK];
  for(int mask=1; mask<(1<<g->k); mask++){
    if(!connected(g,mask)) continue;
    int q=0; for(int c=0;c<g->k;c++) if(mask>>c&1) cl[q++]=c;
    for(int i=0;i<q;i++) s[i]=1;
    while(1){
      int tot=0; LD pre=1, ps=1;
      for(int i=0;i<q;i++){ int d=0; for(int j=0;j<q;j++) if(j!=i && g->adj[cl[i]][cl[j]]) d+=s[j];
        tot+=s[i]; if(s[i]>1) pre*=powl((LD)(s[i]+d), s[i]-1); pre*=binom[g->m[cl[i]]][s[i]]; ps*=s[i]; }
      LD tw=1;
      if(q>1){ for(int i=0;i<q-1;i++){ LD diag=0; for(int j=0;j<q;j++) if(j!=i && g->adj[cl[i]][cl[j]]){ LD w=(LD)s[i]*s[j]; diag+=w; if(j<q-1) A[i][j]=-w; }
                 for(int j=0;j<q-1;j++) if(j!=i && !g->adj[cl[i]][cl[j]]) A[i][j]=0; A[i][i]=diag; }
               tw=detminor(q-1,A); }
      N[tot]+=pre*tw/ps;
      int i=0; while(i<q && s[i]==g->m[cl[i]]){ s[i]=1; i++; } if(i==q) break; s[i]++;
    }
  }
  return n; }
static LD mu(const CG*g){ static LD N[MN]; int n=subtree_counts(g,N); LD a=0,b=0; for(int i=1;i<=n;i++){a+=i*N[i]; b+=N[i];} return a/b; }
static int split(CG*g,int c){ /* make a singleton class for one vertex of class c; return its index */
  if(g->m[c]==1) return c; int u=g->k++; g->m[c]--; g->m[u]=1;
  for(int e=0;e<u;e++){ g->adj[u][e]=g->adj[e][u]=g->adj[c][e]; } g->adj[u][c]=g->adj[c][u]=1; g->adj[u][u]=0; return u; }
int main(int argc,char**argv){
  int verbose=argc>1;
  for(int i=0;i<MN;i++){ binom[i][0]=1; for(int j=1;j<=i;j++) binom[i][j]=binom[i-1][j-1]+(j<i?binom[i-1][j]:0); }
  char line[100000];
  while(fgets(line,sizeof line,stdin)){
    CG g; memset(&g,0,sizeof g); char*p=line; int off;
    if(sscanf(p,"%d%n",&g.k,&off)!=1) continue; p+=off;
    for(int c=0;c<g.k;c++){ sscanf(p,"%d%n",&g.m[c],&off); p+=off; }
    int E; sscanf(p,"%d%n",&E,&off); p+=off;
    for(int e=0;e<E;e++){ int a,b; sscanf(p,"%d %d%n",&a,&b,&off); p+=off; g.adj[a][b]=g.adj[b][a]=1; }
    LD m0=mu(&g); LD best=-1e30; int nup=0, ntype=0; int bc=-1,bd=-1;
    for(int c=0;c<g.k;c++) for(int d=c+1;d<g.k;d++) if(!g.adj[c][d]){
      CG h=g; int u=split(&h,c); int v=split(&h,d); h.adj[u][v]=h.adj[v][u]=1;
      LD dm=mu(&h)-m0; ntype++; if(dm>0) nup++; if(dm>best){best=dm;bc=c;bd=d;}
      if(verbose) printf("  pair %d %d  delta %.15Le\n",c,d,dm);
    }
    line[strcspn(line,"\n")]=0;
    printf("%s | mu %.15Lf types %d up %d maxdelta %.6Le at %d %d\n",line,m0,ntype,nup,best,bc,bd);
    fflush(stdout);
  }
}
