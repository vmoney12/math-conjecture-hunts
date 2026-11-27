// For each graph6 graph, each edge e: AG(G)-AG(G-e) and GA(G)-GA(G-e) in long double; print near zeros.
#include <stdio.h>
#include <string.h>
#include <math.h>
#include <stdlib.h>
#define MAXN 16
int n; unsigned adj[MAXN]; int deg[MAXN];
static long double AG(int x,int y){return (x+y)/(2.0L*sqrtl((long double)x*y));}
static long double GA(int x,int y){return 2.0L*sqrtl((long double)x*y)/(x+y);}
int parse(char*s){int k=0;n=s[0]-63;for(int i=0;i<n;i++){adj[i]=0;}int bit=0;int p=1;int val=0;int cnt=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(cnt==0){val=s[p++]-63;cnt=6;} cnt--; if((val>>cnt)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;} }
 for(int i=0;i<n;i++)deg[i]=__builtin_popcount(adj[i]); return 0;}
int main(int argc,char**argv){char line[256];long long g=0,hitA=0,hitG=0;long double minA=1e9,minG=1e9;
 while(fgets(line,256,stdin)){line[strcspn(line,"\n")]=0;parse(line);g++;
  for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)if(adj[u]>>v&1){int a=deg[u],b=deg[v];
   long double dA=AG(a,b),dG=GA(a,b);
   for(int w=0;w<n;w++)if(w!=v&&(adj[u]>>w&1)){dA+=AG(a,deg[w])-AG(a-1,deg[w]);dG+=GA(a,deg[w])-GA(a-1,deg[w]);}
   for(int w=0;w<n;w++)if(w!=u&&(adj[v]>>w&1)){dA+=AG(b,deg[w])-AG(b-1,deg[w]);dG+=GA(b,deg[w])-GA(b-1,deg[w]);}
   // terms with a-1=0 or b-1=0: AG(0,d) undefined -> those edges vanish; handled since w loop only over other neighbours (none if a==1)
   if(fabsl(dA)<minA)minA=fabsl(dA); if(fabsl(dG)<minG)minG=fabsl(dG);
   if(fabsl(dA)<1e-12){hitA++;printf("AG %s %d %d %.3Le\n",line,u,v,dA);}
   if(fabsl(dG)<1e-12){hitG++;printf("GA %s %d %d %.3Le\n",line,u,v,dG);}
  }}
 fprintf(stderr,"graphs %lld hitAG %lld hitGA %lld minAG %.3Le minGA %.3Le\n",g,hitA,hitG,minA,minG);}
