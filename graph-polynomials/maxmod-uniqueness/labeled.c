/* Independent check: enumerate ALL labeled graphs on n vertices (n<=7), independence polynomial by
   I(G)=I(G-v)+x*I(G-N[v]) recursion on vertex sets; print distinct polynomials with one edge-mask example and count of labeled graphs. */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
static int n; static unsigned adj[8];
static void ip(unsigned S, long long *p){ /* p has 9 slots */
  memset(p,0,9*sizeof(long long)); if(!S){p[0]=1;return;}
  int v=__builtin_ctz(S); long long a[9],b[9]; ip(S&~(1u<<v),a); ip(S&~(adj[v]|(1u<<v)),b);
  for(int i=0;i<9;i++) p[i]=a[i]; for(int i=0;i<8;i++) p[i+1]+=b[i]; }
int main(int argc,char**argv){ n=atoi(argv[1]); int pairs[28][2],m=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){pairs[m][0]=i;pairs[m][1]=j;m++;}
  for(unsigned long e=0;e<(1ul<<m);e++){ memset(adj,0,sizeof adj); for(int k=0;k<m;k++) if(e>>k&1){adj[pairs[k][0]]|=1u<<pairs[k][1]; adj[pairs[k][1]]|=1u<<pairs[k][0];}
    long long p[9]; ip((1u<<n)-1,p); int d=8; while(d>0&&!p[d]) d--; for(int i=0;i<=d;i++) printf("%lld%c",p[i],i==d?' ':','); printf("%lu\n",e); }
  return 0; }
