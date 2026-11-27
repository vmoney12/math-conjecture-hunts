// read trees in sparse6? gentreeg outputs graph6 by default? we use -s? Use default output (sparse6 for gentreeg). Handle graph6 only: run gentreeg with -g? 
#include <stdio.h>
#include <string.h>
#include <stdint.h>
int n; uint32_t adj[32];
void parse(char*s){n=s[0]-63;memset(adj,0,sizeof adj);int p=1,val=0,cnt=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(!cnt){val=s[p++]-63;cnt=6;}cnt--;if((val>>cnt)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}}}
int main(int argc,char**argv){ int D; sscanf(argv[1],"%d",&D); char line[256]; long long ba=-1,br=-1;
 while(fgets(line,256,stdin)){line[strcspn(line,"\n")]=0;parse(line); int d[32],mx=0,ok=1; for(int i=0;i<n;i++){d[i]=__builtin_popcount(adj[i]); if(d[i]>mx)mx=d[i]; if(!(d[i]==1||d[i]==2||d[i]==D)) ok=0;}
  if(mx!=D) continue; long long s=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(adj[i]>>j&1) s+=(long long)(d[i]-d[j])*(d[i]-d[j]);
  if(s>ba)ba=s; if(ok&&s>br)br=s; }
 printf("D %d n %d all %lld restricted %lld\n",D,n,ba,br);}
