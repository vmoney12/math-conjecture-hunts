// Max complementary GA index sqrt(|du^2-dv^2|/max(du,dv)) over graphs (graph6 on stdin); keeps the top values.
#include <stdio.h>
#include <string.h>
#include <math.h>
#define TOP 8
int main(){char line[4096];double best[TOP];char bg[TOP][64];int nb2=0;long tot=0;
 double W[32][32];for(int a=0;a<32;a++)for(int b=0;b<32;b++){int x=a>b?a:b,y=a>b?b:a;W[a][b]=x?sqrt((double)(x*x-y*y))/x:0;}
 int n,deg[32],eu[600],ev[600];
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;n=line[0]-63;memset(deg,0,sizeof deg);
  int idx=1,cur=0,nb=0,me=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(nb==0){cur=line[idx++]-63;nb=6;}int b=(cur>>(nb-1))&1;nb--;if(b){deg[i]++;deg[j]++;eu[me]=i;ev[me]=j;me++;}}
  tot++;double s=0;for(int e=0;e<me;e++)s+=W[deg[eu[e]]][deg[ev[e]]];
  // insert into top list (distinct values within 1e-10 kept separately only if different)
  int pos=nb2;while(pos>0&&best[pos-1]<s)pos--; if(pos<TOP){int lim=nb2<TOP?nb2:TOP-1;for(int k=lim;k>pos;k--){best[k]=best[k-1];strcpy(bg[k],bg[k-1]);}best[pos]=s;strcpy(bg[pos],line);if(nb2<TOP)nb2++;}
 }
 printf("total %ld\n",tot);for(int k=0;k<nb2;k++)printf("%.12f %s\n",best[k],bg[k]);}
