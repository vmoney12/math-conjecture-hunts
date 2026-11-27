// Class [2] graphs on n+1 vertices: read graphs on n vertices with exactly two vertices of degree 3 (rest degree 4),
// add a new vertex joined to both; report min W over the results. (Every [2]-graph arises this way.)
#include <stdio.h>
#include <string.h>
#include <stdint.h>
int n; uint32_t adj[32]; int deg[32];
void parse(char*s){n=s[0]-63;memset(adj,0,sizeof adj);memset(deg,0,sizeof deg);int p=1,val=0,cnt=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(!cnt){val=s[p++]-63;cnt=6;}cnt--;if((val>>cnt)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;deg[i]++;deg[j]++;}}}
long long W(int N){ long long w=0; for(int s=0;s<N;s++){uint32_t seen=1u<<s,fr=seen;int d=0; while(fr){d++;uint32_t nf=0; for(uint32_t f=fr;f;f&=f-1) nf|=adj[__builtin_ctz(f)]; nf&=~seen; if(!nf)break; w+=(long long)d*__builtin_popcount(nf); seen|=nf; fr=nf;}} return w/2;}
int main(){ char line[128]; long long best=1LL<<60,cnt=0,tot=0; char wit[128]="";
 while(fgets(line,128,stdin)){ line[strcspn(line,"\n")]=0; parse(line); int a=-1,b=-1,ok=1;
  for(int i=0;i<n;i++){ if(deg[i]==3){ if(a<0)a=i; else if(b<0)b=i; else ok=0;} else if(deg[i]!=4) ok=0; }
  if(!ok||b<0) continue; adj[n]=(1u<<a)|(1u<<b); adj[a]|=1u<<n; adj[b]|=1u<<n; long long w=W(n+1); tot++;
  if(w<best){best=w;cnt=0;strcpy(wit,line);} if(w==best)cnt++; }
 printf("class [2] on n=%d: graphs %lld minW %lld count %lld (from %s)\n",n+1,tot,best,cnt,wit); }
