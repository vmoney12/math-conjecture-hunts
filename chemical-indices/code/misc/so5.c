#include <stdio.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
int n; uint32_t adj[32]; int deg[32];
void parse(char*s){n=s[0]-63;memset(adj,0,sizeof adj);int p=1,val=0,cnt=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(!cnt){val=s[p++]-63;cnt=6;}cnt--;if((val>>cnt)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}}
 for(int i=0;i<n;i++)deg[i]=__builtin_popcount(adj[i]);}
int main(){char line[128];double best=-1,second=-1;char arg[20][64];int na=0;
 while(fgets(line,128,stdin)){line[strcspn(line,"\n")]=0;parse(line);double s=0;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(adj[i]>>j&1){double a=deg[i],b=deg[j];s+=fabs(a*a-b*b)/(sqrt(2.0)+2*sqrt(a*a+b*b));}
  s*=2*M_PI;
  if(s>best+1e-9){second=best;best=s;na=0;} else if(s<best-1e-9 && s>second) second=s;
  if(fabs(s-best)<1e-9&&na<20)strcpy(arg[na++],line);}
 printf("n %d maxSO5 %.9f #max %d second %.9f",n,best,na,second);for(int i=0;i<na;i++)printf(" %s",arg[i]);printf("\n");}
