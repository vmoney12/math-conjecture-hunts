// efx_enum n m eps < matrix  : enumerate all n^m complete allocations; for each with max violation <= eps
// (violation measured with each agent's values scaled to sum 1) print: code maxviol i j g
// code = assignment of goods 0..m-1 as base-n digits (good 0 first). Prints "MIN <value>" at the end.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 6
#define MAXM 13
int n,m; double W[MAXN][MAXM]; int asg[MAXM]; double eps; double gmin=1e300; long nnear=0;
double S[MAXN][MAXN]; int MI[MAXN][MAXN]; double MV[MAXN][MAXN]; int cntb[MAXN];
void leaf(void){
  for(int i=0;i<n;i++) for(int a=0;a<n;a++){ S[i][a]=0; MV[i][a]=1e300; MI[i][a]=-1; }
  memset(cntb,0,sizeof cntb);
  for(int g=0;g<m;g++){ int a=asg[g]; cntb[a]++; for(int i=0;i<n;i++){ S[i][a]+=W[i][g]; if(W[i][g]<MV[i][a]){ MV[i][a]=W[i][g]; MI[i][a]=g; } } }
  double mx=-1e300, mx2=-1e300; int bi=-1,bj=-1,bg=-1;
  for(int i=0;i<n;i++) for(int j=0;j<n;j++){ if(i==j||!cntb[j]) continue; double d=S[i][j]-MV[i][j]-S[i][i]; if(d>mx) mx=d;
      if(cntb[j]>=2 && d>mx2){ mx2=d; bi=i; bj=j; bg=MI[i][j]; } }
  if(mx<gmin) gmin=mx;
  if(mx<=eps){ nnear++; for(int g=0;g<m;g++) putchar('0'+asg[g]); printf(" %.9g %d %d %d\n",mx,bi,bj,bg); }
}
void dfs(int g){ if(g==m){ leaf(); return; } for(int a=0;a<n;a++){ asg[g]=a; dfs(g+1); } }
int main(int argc,char**argv){ n=atoi(argv[1]); m=atoi(argv[2]); eps=atof(argv[3]);
  for(int i=0;i<n;i++){ double t=0; for(int g=0;g<m;g++){ if(scanf("%lf",&W[i][g])!=1) return 1; t+=W[i][g]; } for(int g=0;g<m;g++) W[i][g]/=t; }
  dfs(0); printf("MIN %.12g NEAR %ld\n",gmin,nnear); return 0; }
