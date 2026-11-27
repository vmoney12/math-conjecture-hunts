// For each graph H (graph6 on stdin, no isolated vertices, k edges): cost = sum d/(d+1), E = sum_{uv} ((1+du)/(1+dv)+(1+dv)/(1+du)).
// SDD(K1 v (H u iso)) = (n-1)(n-1-cost) + 1 + 2k/(n-1) + E. Output per H: cost E nv g6
#include <stdio.h>
#include <string.h>
#include <stdint.h>
int n; uint32_t adj[32];
void parse(char*s){n=s[0]-63;memset(adj,0,sizeof adj);int p=1,val=0,cnt=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(!cnt){val=s[p++]-63;cnt=6;}cnt--;if((val>>cnt)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}}}
int main(){char line[256];
 while(fgets(line,256,stdin)){line[strcspn(line,"\n")]=0;parse(line);
  int d[32]; for(int i=0;i<n;i++) d[i]=__builtin_popcount(adj[i]);
  long double c=0,E=0; for(int i=0;i<n;i++){c+=(long double)d[i]/(d[i]+1); for(int j=i+1;j<n;j++) if(adj[i]>>j&1) E+=(long double)(1+d[i])/(1+d[j])+(long double)(1+d[j])/(1+d[i]);}
  printf("%.15Lf %.15Lf %d %s\n",c,E,n,line);}}
