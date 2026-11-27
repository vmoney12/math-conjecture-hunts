#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
/* read trees in sparse6 or graph6? gentreeg outputs sparse6 by default; use -g? we read graph6 */
int main(int argc,char**argv){ char s[1024]; double mn[64]; long cnt[64]; char w[64][256]; int N=0;
 for(int i=0;i<64;i++){mn[i]=1e18;cnt[i]=0;}
 while(fgets(s,1024,stdin)){ int n=s[0]-63; N=n; static int adj[64][64]; memset(adj,0,sizeof adj); int deg[64]={0};
  int k=0,v=0; char*p=s+1; for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(k==0){v=*p++-63;k=6;} k--; if((v>>k)&1){adj[i][j]=adj[j][i]=1;deg[i]++;deg[j]++;} }
  double t=0; int L=0; for(int i=0;i<n;i++) if(deg[i]==1) L++;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++) if(adj[i][j]){ double a=deg[i],b=deg[j]; t+=sqrt(a*a+b*b+a*b);}
  s[strcspn(s,"\n")]=0;
  if(t<mn[L]-1e-9){mn[L]=t;cnt[L]=0; strcpy(w[L],s);} if(fabs(t-mn[L])<=1e-9) cnt[L]++; }
 for(int L=2;L<N;L++) if(cnt[L]) printf("n %d k %d min %.12f cnt %ld ex %s\n",N,L,mn[L],cnt[L],w[L]); }
