// read graph6 (n<=32), compute Wiener index and diameter; per diameter keep min W and max W (and a g6 witness)
#include <stdio.h>
#include <string.h>
#include <stdint.h>
int n; uint32_t adj[32];
void parse(char*s){n=s[0]-63;memset(adj,0,sizeof adj);int p=1,val=0,cnt=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(!cnt){val=s[p++]-63;cnt=6;}cnt--;if((val>>cnt)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}}}
int main(){char line[256];long long minW[40],maxW[40],cnt[40];char wmin[40][64],wmax[40][64];
 for(int d=0;d<40;d++){minW[d]=1LL<<60;maxW[d]=-1;cnt[d]=0;}
 while(fgets(line,256,stdin)){line[strcspn(line,"\n")]=0;parse(line);long long W=0;int diam=0;
  for(int s=0;s<n;s++){uint32_t seen=1u<<s,fr=1u<<s;int dist=0;
   while(fr){dist++;uint32_t nf=0;for(uint32_t f=fr;f;f&=f-1){nf|=adj[__builtin_ctz(f)];}nf&=~seen;if(!nf)break;W+=(long long)dist*__builtin_popcount(nf);seen|=nf;fr=nf;if(dist>diam)diam=dist;}
   if(seen!=((n==32)?0xffffffffu:((1u<<n)-1))){diam=39;}}
  W/=2;cnt[diam]++;
  if(W<minW[diam]){minW[diam]=W;strcpy(wmin[diam],line);} if(W>maxW[diam]){maxW[diam]=W;strcpy(wmax[diam],line);} }
 for(int d=0;d<40;d++)if(cnt[d])printf("diam %d count %lld minW %lld %s maxW %lld %s\n",d,cnt[d],minW[d],wmin[d],maxW[d],wmax[d]);}
