/* Edge cover polynomial E(G,x)=sum_U (-1)^|U| (1+x)^{e(G-U)} for graph6 input, n<=20.
   Output: g6 mindeg | e_0..e_m  (exact int64). Option argv[1]="newton2": only print graphs with mindeg==2,
   connected, not a cycle, whose coefficients satisfy Newton's inequalities (necessary for real roots). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef __int128 i128;
static long long binom[64][64];
int main(int argc, char **argv) {
  int newton2 = argc>1 && (!strcmp(argv[1],"newton2")||!strcmp(argv[1],"newton3")); int want3 = argc>1 && !strcmp(argv[1],"newton3");
  for (int i=0;i<64;i++){ binom[i][0]=1; for(int j=1;j<=i;j++) binom[i][j]=binom[i-1][j-1]+(j<=i-1?binom[i-1][j]:0);} 
  char line[512]; static int ecount[1<<20];
  long long tot=0, out=0;
  while (fgets(line,sizeof line,stdin)) {
    int n=line[0]-63; if(n<1||n>20) continue;
    uint32_t adj[20]={0}; int bit=0; const char *p=line+1; int m=0;
    for (int j=1;j<n;j++) for (int i=0;i<j;i++){ int b=((p[bit/6]-63)>>(5-bit%6))&1; bit++; if(b){adj[i]|=1u<<j; adj[j]|=1u<<i; m++;} }
    int deg[20], mind=99; for(int v=0;v<n;v++){deg[v]=__builtin_popcount(adj[v]); if(deg[v]<mind) mind=deg[v];}
    tot++;
    if (newton2 && !want3) { if (mind!=2) continue; int allc=1; for(int v=0;v<n;v++) if(deg[v]!=2) allc=0; if (allc) continue; }
    if (want3 && mind<3) continue;
    long long h[200]={0};
    uint32_t full=(1u<<n)-1; ecount[0]=0;
    for (uint32_t W=1; W<=full; W++) { int v=__builtin_ctz(W); uint32_t rest=W&(W-1); ecount[W]=ecount[rest]+__builtin_popcount(adj[v]&rest); }
    for (uint32_t W=0; W<=full; W++) { int u=n-__builtin_popcount(W); h[ecount[W]] += (u&1)?-1:1; }
    long long e[200]={0};
    for (int j=0;j<=m;j++) if (h[j]) for (int k=0;k<=j;k++) e[k]+=h[j]*binom[j][k];
    if (newton2) { /* Newton: e_k^2 * (k/(k+1)) * ((m-k)/(m-k+1))... use ULC form: e_k^2 >= e_{k-1} e_{k+1} (1+1/k)(1+1/(d-k)), d=deg */
      int lo=0; while(lo<=m && e[lo]==0) lo++;
      int dd=m-lo; /* reduced degree after removing x^lo */
      int ok=1;
      for (int k=lo+1;k<m;k++) { int j=k-lo; /* Newton: a_j^2 j(dd-j) >= a_{j-1}a_{j+1}(j+1)(dd-j+1) */
        i128 L=(i128)e[k]*e[k]*(i128)j*(dd-j); i128 R=(i128)e[k-1]*e[k+1]*(i128)(j+1)*(dd-j+1);
        if (L<R) { ok=0; break; } }
      if (!ok) continue;
    }
    out++;
    line[strcspn(line,"\n")]=0; printf("%s %d |",line,mind); for(int k=0;k<=m;k++) printf(" %lld",e[k]); printf("\n");
  }
  fprintf(stderr,"graphs=%lld printed=%lld\n",tot,out);
  return 0;
}
