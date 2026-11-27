// Theta = ABC - ABS over trees from gentreeg -p (parent arrays). Prints n, count, t_n (Theta<0), min |Theta|, near-zero trees.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static long double F[64][64];
int main(){
  for(int x=1;x<64;x++)for(int y=1;y<64;y++){ long double s=x+y, p=(long double)x*y;
    F[x][y]= (s>2)? sqrtl((s-2)/p)-sqrtl((s-2)/s) : 0; }
  char line[1024]; long cnt[64]={0}, neg[64]={0}; long double mn[64]; for(int i=0;i<64;i++) mn[i]=1e9;
  int par[64], deg[64];
  while(fgets(line,sizeof line,stdin)){
    if(line[0]=='>'||line[0]=='\n') continue;
    int n=0; char *p=line; char *e;
    while(1){ long v=strtol(p,&e,10); if(e==p) break; par[n++]=(int)v; p=e; }
    if(n<3) continue;
    for(int i=0;i<n;i++) deg[i]=0;
    for(int i=0;i<n;i++) if(par[i]>0){ deg[i]++; deg[par[i]-1]++; }
    long double t=0; for(int i=0;i<n;i++) if(par[i]>0) t+=F[deg[i]][deg[par[i]-1]];
    cnt[n]++; if(t<0) neg[n]++;
    long double a=fabsl(t); if(a<mn[n]) mn[n]=a;
    if(a<1e-9){ printf("NEAR %d %.3Le :",n,t); for(int i=0;i<n;i++) printf(" %d",par[i]); printf("\n"); fflush(stdout);} 
  }
  for(int n=0;n<64;n++) if(cnt[n]) printf("n %d trees %ld t_n %ld minabs %.6Le\n",n,cnt[n],neg[n],mn[n]);
  return 0;
}
