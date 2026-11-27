#include <stdio.h>
#include <string.h>
#include "mu.h"
int main(){ char s[256]; long cnt=0,viol=0; double best=-1e9; char bg[64]="";
 while(fgets(s,sizeof s,stdin)){ s[strcspn(s,"\n")]=0; int n=s[0]-63; U adj[32]={0}; int deg[32]={0},bit=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int byte=bit/6,off=5-bit%6; if(((s[1+byte]-63)>>off)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;deg[i]++;deg[j]++;} bit++;}
  double H=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(adj[i]>>j&1) H+=2.0/(deg[i]+deg[j]);
  int mu=mustar(n,adj); cnt++; double sl=mu-H; if(sl>1e-9){viol++; if(viol<=20) printf("VIOL %s mu=%d H=%.9f\n",s,mu,H);} if(sl>best){best=sl;strcpy(bg,s);}
 }
 printf("graphs %ld viol %ld max(mu*-H) %.9f at %s\n",cnt,viol,best,bg);}
