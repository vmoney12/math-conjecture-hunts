#include <stdio.h>
#include <string.h>
#include <math.h>
/* EUS = sum sqrt(du^2+dv^2+du dv); keep max and min with up to 6 witnesses */
int main(){ char s[512]; double mx=-1,mn=1e18; char wmx[6][512],wmn[6][512]; int cx=0,cn=0; long cnt=0; int N=0;
 while(fgets(s,512,stdin)){ int n=s[0]-63; N=n; int adj[64][64]; memset(adj,0,sizeof adj); int deg[64]={0};
  int k=0,v=0; char*p=s+1; for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(k==0){v=*p++-63;k=6;} k--; if((v>>k)&1){adj[i][j]=adj[j][i]=1;deg[i]++;deg[j]++;} }
  double t=0; for(int j=1;j<n;j++) for(int i=0;i<j;i++) if(adj[i][j]){ double a=deg[i],b=deg[j]; t+=sqrt(a*a+b*b+a*b);} cnt++;
  s[strcspn(s,"\n")]=0;
  if(t>mx+1e-9){mx=t;cx=0;} if(fabs(t-mx)<=1e-9 && cx<6) strcpy(wmx[cx++],s);
  if(t<mn-1e-9){mn=t;cn=0;} if(fabs(t-mn)<=1e-9 && cn<6) strcpy(wmn[cn++],s); }
 printf("n %d graphs %ld max %.12f cnt %d :",N,cnt,mx,cx); for(int i=0;i<cx;i++) printf(" %s",wmx[i]); printf("\n");
 printf("n %d min %.12f cnt %d :",N,mn,cn); for(int i=0;i<cn;i++) printf(" %s",wmn[i]); printf("\n"); }
