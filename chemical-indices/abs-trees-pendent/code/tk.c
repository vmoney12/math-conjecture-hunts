#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
/* min ABS over trees (graph6 on stdin) per number of leaves; keep up to 30 minimizers */
#define MX 30
int main(int argc,char**argv){ char s[1024]; double mn[64]; long cnt[64]; static char w[64][MX][64]; int N=0;
 double h[200]; for(int i=2;i<200;i++) h[i]=sqrt((i-2.0)/i);
 for(int i=0;i<64;i++){mn[i]=1e18;cnt[i]=0;}
 while(fgets(s,1024,stdin)){ int n=s[0]-63; N=n; static int ea[64],eb[64]; int deg[64]={0}; int m=0;
  int k=0,v=0; char*p=s+1; for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(k==0){v=*p++-63;k=6;} k--; if((v>>k)&1){ea[m]=i;eb[m]=j;m++;deg[i]++;deg[j]++;} }
  double t=0; int L=0; for(int i=0;i<n;i++) if(deg[i]==1) L++;
  for(int e=0;e<m;e++) t+=h[deg[ea[e]]+deg[eb[e]]];
  s[strcspn(s,"\n")]=0;
  if(t<mn[L]-1e-9){mn[L]=t;cnt[L]=0;}
  if(fabs(t-mn[L])<=1e-9){ if(cnt[L]<MX) strcpy(w[L][cnt[L]],s); cnt[L]++; } }
 for(int L=2;L<N;L++) if(cnt[L]){ printf("n %d p %d min %.12f cnt %ld",N,L,mn[L],cnt[L]); for(int i=0;i<cnt[L]&&i<MX;i++) printf(" %s",w[L][i]); printf("\n"); } }
