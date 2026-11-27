// max Wiener index of the line graph over connected graphs read as graph6 (n<=16); prints all maximizers
#include <stdio.h>
#include <string.h>
#include <stdint.h>
int n; uint32_t adj[16]; int D[16][16];
void parse(char*s){n=s[0]-63;memset(adj,0,sizeof adj);int p=1,val=0,cnt=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(!cnt){val=s[p++]-63;cnt=6;}cnt--;if((val>>cnt)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}}}
int main(){char line[128];long long best=-1;static char arg[200][64];int na=0;int E[200][2];
 while(fgets(line,128,stdin)){line[strcspn(line,"\n")]=0;parse(line);
  for(int s=0;s<n;s++){for(int t=0;t<n;t++)D[s][t]=99;D[s][s]=0;uint32_t seen=1u<<s,fr=1u<<s;int d=0;
   while(fr){d++;uint32_t nf=0;for(uint32_t f=fr;f;f&=f-1)nf|=adj[__builtin_ctz(f)];nf&=~seen;for(uint32_t f=nf;f;f&=f-1)D[s][__builtin_ctz(f)]=d;seen|=nf;fr=nf;}}
  int m=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(adj[i]>>j&1){E[m][0]=i;E[m][1]=j;m++;}
  long long W=0;for(int x=0;x<m;x++)for(int y=x+1;y<m;y++){int a=E[x][0],b=E[x][1],c=E[y][0],d=E[y][1];
   int mn=D[a][c];if(D[a][d]<mn)mn=D[a][d];if(D[b][c]<mn)mn=D[b][c];if(D[b][d]<mn)mn=D[b][d];W+=mn+1;}
  if(W>best){best=W;na=0;} if(W==best&&na<200){strcpy(arg[na++],line);} }
 printf("n %d maxWL %lld count %d\n",n,best,na);for(int i=0;i<na;i++)printf("%s\n",arg[i]);}
