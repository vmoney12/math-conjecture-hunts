// Max ABC_alpha over graphs (graph6 on stdin) with a perfect matching. Prints per alpha: max value, claimed, and best graph6.
// Usage: gentreeg 2m | ./pm tree m    or   geng -c 2m 2m:2m | ./pm uni m
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 32
int n,adj[MAXN][MAXN],deg[MAXN];
int matched[MAXN];
int pm_rec(){int u=-1;for(int i=0;i<n;i++)if(!matched[i]){u=i;break;} if(u<0)return 1;
 matched[u]=1; for(int k=0;k<deg[u];k++){int v=adj[u][k]; if(!matched[v]){matched[v]=1; if(pm_rec()){matched[v]=0;matched[u]=0;return 1;} matched[v]=0;}}
 matched[u]=0; return 0;}
int main(int argc,char**argv){
 int uni=strcmp(argv[1],"uni")==0; int m=atoi(argv[2]);
 double AL[]={0.05,0.1,0.25,0.5,0.75,1.0}; int NA=6; double best[6]; char bestg[6][256]; long cnt=0,tot=0;
 for(int a=0;a<NA;a++)best[a]=-1;
 char line[4096];
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&(line[L-1]=='\n'))line[--L]=0;n=line[0]-63;memset(deg,0,sizeof deg);
  int idx=1,cur=0,nb=0;int eu[200],ev[200],me=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(nb==0){cur=line[idx++]-63;nb=6;}int b=(cur>>(nb-1))&1;nb--;if(b){adj[i][deg[i]++]=j;adj[j][deg[j]++]=i;eu[me]=i;ev[me]=j;me++;}}
  tot++; memset(matched,0,sizeof matched); if(!pm_rec())continue; cnt++;
  for(int a=0;a<NA;a++){double s=0;for(int e=0;e<me;e++){double x=deg[eu[e]],y=deg[ev[e]];s+=pow((x+y-2)/(x*y),AL[a]);}
   if(s>best[a]+1e-12){best[a]=s;strcpy(bestg[a],line);}}
 }
 printf("%s 2m=%d: %ld graphs, %ld with a perfect matching\n",uni?"unicyclic":"trees",2*m,tot,cnt);
 for(int a=0;a<NA;a++){double al=AL[a],A=pow(0.5,al),f33=pow(4.0/9,al),f31=pow(2.0/3,al);
  double cl= uni? (m==2? 3*A+f31 : m*(f33+f31)) : 4*A+(m-3)*f33+(m-2)*f31;
  printf("  alpha=%.2f max %.10f claimed %.10f %s best %s\n",al,best[a],cl, best[a]>cl+1e-9?"BEATEN":(fabs(best[a]-cl)<1e-9?"equal":"claimed-not-attained?"),bestg[a]);}
}
