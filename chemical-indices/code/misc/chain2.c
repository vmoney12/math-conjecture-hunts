// Conj 24 (Filipovski-Dimitrov-Knor-Skrekovski, arXiv 2411.04881): among connected triangle-free graphs of order n,
// max sigma_t = sum_{pairs}(d_u-d_v)^2 = n*S2 - 4m^2 is attained by a complete bipartite graph.
// Test: all connected bipartite chain (difference) graphs, parts a+b=n, rows r_1=b>=r_2>=...>=r_a>=1.
// S2 = sum_i r_i^2 + sum_j c_j^2 = sum_i (r_i^2 + (2i-1) r_i).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){ int n0=atoi(argv[1]), n1=atoi(argv[2]);
 for(int n=n0;n<=n1;n++){
  long long bestKB=-1; int bestA=0;
  for(int a=1;a<n;a++){ long long b=n-a, v=a*b*(b-a)*(b-a); if(v>bestKB){bestKB=v;bestA=a;} }
  long long bestCh=-1; int ba=0; long long bm=0; long long bS2=0; int bcomplete=0;
  for(int a=1;a<=n/2;a++){ int b=n-a; int M=a*b;
    // dp[r][m] = max S2 over first i rows with r_i = r, total m; -1 = impossible
    long long *dp=malloc(sizeof(long long)*(b+1)*(M+1)), *nd=malloc(sizeof(long long)*(b+1)*(M+1));
    for(int k=0;k<(b+1)*(M+1);k++) dp[k]=-1;
    for(int r=1;r<=b;r++) dp[r*(M+1)+r]=(long long)r*r+r; // row 1 any r (isolated B vertices allowed)
    for(int i=2;i<=a;i++){
      for(int k=0;k<(b+1)*(M+1);k++) nd[k]=-1;
      // prefix max over r'>=r: best[m] for r' >= r
      long long *pm=malloc(sizeof(long long)*(M+1)); for(int m=0;m<=M;m++) pm[m]=-1;
      for(int r=b;r>=1;r--){
        for(int m=0;m<=M;m++){ long long v=dp[r*(M+1)+m]; if(v>pm[m]) pm[m]=v; }
        long long add=(long long)r*r+(2LL*i-1)*r;
        for(int m=0;m+r<=M;m++) if(pm[m]>=0){ long long v=pm[m]+add; if(v>nd[r*(M+1)+m+r]) nd[r*(M+1)+m+r]=v; }
      }
      free(pm); long long*t=dp;dp=nd;nd=t;
    }
    for(int r=1;r<=b;r++) for(int m=0;m<=M;m++){ long long s=dp[r*(M+1)+m]; if(s<0) continue;
      long long sig=(long long)n*s-4LL*m*m;
      if(sig>bestCh){bestCh=sig;ba=a;bm=m;bS2=s;bcomplete=(m==(long long)a*b);} }
    free(dp);free(nd);
  }
  printf("n %d bestKB %lld (a=%d) bestChain %lld (a=%d m=%lld complete=%d) %s\n",n,bestKB,bestA,bestCh,ba,bm,bcomplete,bestCh>bestKB?"CHAIN BEATS K_ab":"");
  fflush(stdout);
 }}
