#include <stdio.h>
#include <string.h>
#include <math.h>
/* For chemical unicyclic input: max EUS, number of maximisers, number of graphs with the claimed structure,
   and whether every maximiser has the structure and vice versa. */
int main(){ char s[512]; double mx=-1; long cmx=0,cstruct=0,both=0,cnt=0; int N=0; double tol=1e-9;
 static double val[4000000]; static char isS[4000000];
 while(fgets(s,512,stdin)){ int n=s[0]-63; N=n; int adj[64][64]; memset(adj,0,sizeof adj); int deg[64]={0};
  int k=0,v=0; char*p=s+1; for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(k==0){v=*p++-63;k=6;} k--; if((v>>k)&1){adj[i][j]=adj[j][i]=1;deg[i]++;deg[j]++;} }
  double t=0; for(int j=1;j<n;j++) for(int i=0;i<j;i++) if(adj[i][j]){ double a=deg[i],b=deg[j]; t+=sqrt(a*a+b*b+a*b);}
  int c[5]={0}; for(int i=0;i<n;i++) c[deg[i]]++;
  int st=0;
  if(n%3==0) st=(c[2]==0&&c[3]==0);
  else if(n%3==1){ if(c[3]==0&&c[2]==1){ for(int i=0;i<n;i++) if(deg[i]==2){ int ok=1; for(int j=0;j<n;j++) if(adj[i][j]&&deg[j]!=4) ok=0; st=ok;} } }
  else { if(c[2]==0&&c[3]==1){ for(int i=0;i<n;i++) if(deg[i]==3){ int ok=1; for(int j=0;j<n;j++) if(adj[i][j]&&deg[j]!=4) ok=0; st=ok;} } }
  val[cnt]=t; isS[cnt]=st; cnt++; if(t>mx) mx=t; }
 for(long i=0;i<cnt;i++){ int m=fabs(val[i]-mx)<=tol; cmx+=m; cstruct+=isS[i]; both+=(m&&isS[i]); }
 int K=N/3; double r21=sqrt(21),r3=sqrt(3),r7=sqrt(7),r37=sqrt(37); double F;
 if(N%3==0) F=K*(2*r21+4*r3); else if(N%3==1) F=2*K*r21+4*r7+4*r3*(K-1); else F=(2*K+1)*r21+3*r37+4*r3*(K-2);
 printf("n %d graphs %ld max %.12f formula %.12f diff %.2e maximisers %ld structured %ld both %ld\n",N,cnt,mx,F,mx-F,cmx,cstruct,both); }
