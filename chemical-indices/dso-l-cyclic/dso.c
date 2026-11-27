// min DSO per edge count m over connected graphs (graph6); report minimizer edge-type signature
#include <stdio.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
int n; uint32_t adj[32]; int deg[32];
void parse(char*s){n=s[0]-63;memset(adj,0,sizeof adj);int p=1,val=0,cnt=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(!cnt){val=s[p++]-63;cnt=6;}cnt--;if((val>>cnt)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}}
 for(int i=0;i<n;i++)deg[i]=__builtin_popcount(adj[i]);}
int main(){char line[128];double best[100];char sig[100][256];int nb[100];for(int i=0;i<100;i++){best[i]=1e18;nb[i]=0;}
 while(fgets(line,128,stdin)){line[strcspn(line,"\n")]=0;parse(line);int m=0;double s=0;int t22=0,t23=0,t33=0,other=0;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(adj[i]>>j&1){m++;int a=deg[i],b=deg[j];s+=sqrt((double)a*a+(double)b*b)/(a+b);
   if(a==2&&b==2)t22++;else if((a==2&&b==3)||(a==3&&b==2))t23++;else if(a==3&&b==3)t33++;else other++;}
  char g[256];sprintf(g,"m22=%d m23=%d m33=%d other=%d",t22,t23,t33,other);
  if(s<best[m]-1e-12){best[m]=s;nb[m]=0;sig[m][0]=0;}
  if(fabs(s-best[m])<1e-12){nb[m]++;if(!strstr(sig[m],g)&&strlen(sig[m])<200){strcat(sig[m],g);strcat(sig[m],"; ");}}}
 for(int m=0;m<100;m++)if(best[m]<1e17){int l=m-n+1;if(l>=3&&n>=2*(l-1))printf("n %d m %d l %d minDSO %.12f #min %d types: %s\n",n,m,l,best[m],nb[m],sig[m]);}}
