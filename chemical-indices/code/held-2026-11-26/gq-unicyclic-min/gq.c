// Min GQ = sum sqrt(2xy/(x^2+y^2)) over graphs on stdin; prints min, count, graph6.
#include <stdio.h>
#include <string.h>
#include <math.h>
int main(){double best=1e300;long nb=0,tot=0;char bg[64]="";int N=0;char line[256];
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;int n=line[0]-63;N=n;int deg[32]={0},eu[64],ev[64],me=0;
  int idx=1,cur=0,k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==0){cur=line[idx++]-63;k=6;}int b=(cur>>(k-1))&1;k--;if(b){deg[i]++;deg[j]++;eu[me]=i;ev[me]=j;me++;}}
  double s=0;for(int e=0;e<me;e++){double x=deg[eu[e]],y=deg[ev[e]];s+=sqrt(2*x*y/(x*x+y*y));}
  tot++; if(s<best-1e-10){best=s;nb=1;strcpy(bg,line);}else if(fabs(s-best)<=1e-10)nb++;}
 printf("n=%d graphs=%ld GQmin %.10f x%ld %s\n",N,tot,best,nb,bg);}
