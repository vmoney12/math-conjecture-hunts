// min (and max) HSO over trees grouped by number of leaves k; prints min value, count, example
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
double mn[64],mx[64]; long cmin[64],cnt[64]; char ex[64][128];
int main(){char line[256];int N=0;for(int k=0;k<64;k++){mn[k]=1e18;mx[k]=-1;cmin[k]=0;cnt[k]=0;}
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;int n=line[0]-63;N=n;int deg[64]={0},eu[64],ev[64],me=0;
  int idx=1,cur=0,k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==0){cur=line[idx++]-63;k=6;}int b=(cur>>(k-1))&1;k--;if(b){deg[i]++;deg[j]++;eu[me]=i;ev[me]=j;me++;}}
  double s=0;for(int e=0;e<me;e++){double x=deg[eu[e]],y=deg[ev[e]];double m=x<y?x:y;s+=sqrt(x*x+y*y)/m;}
  int lv=0;for(int i=0;i<n;i++)if(deg[i]==1)lv++;
  cnt[lv]++; if(s<mn[lv]-1e-9){mn[lv]=s;cmin[lv]=1;strcpy(ex[lv],line);} else if(fabs(s-mn[lv])<1e-9)cmin[lv]++;}
 for(int k=2;k<N;k++)if(cnt[k])printf("n=%d k=%d min %.10f x%ld %s\n",N,k,mn[k],cmin[k],ex[k]);}
