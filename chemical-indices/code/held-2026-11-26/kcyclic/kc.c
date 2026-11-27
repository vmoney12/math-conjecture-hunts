// For graphs (graph6 on stdin), track min and max of several BID indices; print extremal graph6, degree multiset, m22,m33.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define NI 9
const char*NM[NI]={"SO","EU","RSO","REU","ESO","ZSO","RES","RZS","R32"};
double F(int i,double x,double y){double a=x-1,b=y-1;switch(i){
case 0:return sqrt(x*x+y*y);case 1:return sqrt(x*x+y*y+x*y);case 2:return sqrt(a*a+b*b);case 3:return sqrt(a*a+b*b+a*b);
case 4:return (x+y)*sqrt(x*x+y*y);case 5:return x*y*sqrt(x*x+y*y);case 6:return (x+y-2)*sqrt(a*a+b*b);case 7:return a*b*sqrt(a*a+b*b);case 8:return pow(x*y,1.5);}return 0;}
int main(){char line[4096];double mn[NI],mx[NI];static char gmn[NI][64][64],gmx[NI][64][64];int cmn[NI],cmx[NI];long tot=0;
for(int i=0;i<NI;i++){mn[i]=1e18;mx[i]=-1e18;cmn[i]=cmx[i]=0;}
int n,deg[32],eu[200],ev[200];
while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;n=line[0]-63;memset(deg,0,sizeof deg);
 int idx=1,cur=0,nb=0,me=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(nb==0){cur=line[idx++]-63;nb=6;}int b=(cur>>(nb-1))&1;nb--;if(b){deg[i]++;deg[j]++;eu[me]=i;ev[me]=j;me++;}}
 tot++;
 for(int k=0;k<NI;k++){double s=0;for(int e=0;e<me;e++)s+=F(k,deg[eu[e]],deg[ev[e]]);
  if(s<mn[k]-1e-9){mn[k]=s;strcpy(gmn[k][0],line);cmn[k]=1;}else if(fabs(s-mn[k])<1e-9){if(cmn[k]<64)strcpy(gmn[k][cmn[k]],line);cmn[k]++;}
  if(s>mx[k]+1e-9){mx[k]=s;strcpy(gmx[k][0],line);cmx[k]=1;}else if(fabs(s-mx[k])<1e-9){if(cmx[k]<64)strcpy(gmx[k][cmx[k]],line);cmx[k]++;}}
}
printf("total %ld\n",tot);
for(int k=0;k<NI;k++){printf("%s MIN %.12f %d",NM[k],mn[k],cmn[k]);for(int j=0;j<cmn[k]&&j<64;j++)printf(" %s",gmn[k][j]);printf("\n%s MAX %.12f %d",NM[k],mx[k],cmx[k]);for(int j=0;j<cmx[k]&&j<64;j++)printf(" %s",gmx[k][j]);printf("\n");}}
