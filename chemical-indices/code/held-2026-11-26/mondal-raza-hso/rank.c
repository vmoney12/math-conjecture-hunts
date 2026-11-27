// Keep the K smallest (or largest) distinct values of an edge-degree index over graphs on stdin (graph6).
// Usage: ./rank <index> <K> <min|max>   index: hso = sqrt(x^2+y^2)/min(x,y)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define KMAX 64
double val[KMAX]; long cnt[KMAX]; char ex[KMAX][64]; int nv=0,K; int sgn;
int which;
double f(double x,double y){ double mn=x<y?x:y;
  if(which==0) return sqrt(x*x+y*y)/mn;
  return 0;}
void insert(double v,const char*g){ double w=sgn*v;
  for(int i=0;i<nv;i++){ if(fabs(sgn*val[i]-w)<1e-9){cnt[i]++;return;} }
  if(nv==K && w>=sgn*val[nv-1]) return;
  int pos=nv<K?nv:K-1; if(nv<K)nv++;
  while(pos>0 && sgn*val[pos-1]>w){val[pos]=val[pos-1];cnt[pos]=cnt[pos-1];strcpy(ex[pos],ex[pos-1]);pos--;}
  val[pos]=v;cnt[pos]=1;strcpy(ex[pos],g);}
int main(int argc,char**argv){ which=strcmp(argv[1],"hso")==0?0:-1; K=atoi(argv[2]); sgn=strcmp(argv[3],"max")==0?-1:1;
 char line[256]; long tot=0; int N=0;
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;int n=line[0]-63;N=n;int deg[64]={0},eu[128],ev[128],me=0;
  int idx=1,cur=0,k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==0){cur=line[idx++]-63;k=6;}int b=(cur>>(k-1))&1;k--;if(b){deg[i]++;deg[j]++;eu[me]=i;ev[me]=j;me++;}}
  double s=0;for(int e=0;e<me;e++)s+=f(deg[eu[e]],deg[ev[e]]); tot++; insert(s,line);}
 printf("n=%d graphs=%ld\n",N,tot); for(int i=0;i<nv;i++)printf("  %2d %.10f x%ld %s\n",i+1,val[i],cnt[i],ex[i]);}
