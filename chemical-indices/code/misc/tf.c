// all connected triangle-free graphs from geng -ct: sigma_t = n*S2 - 4m^2; check max is complete bipartite,
// and check the proof's bounds: bipartite non-complete-bipartite => sigma <= n^4/16 - n(n-2); non-bipartite => sigma <= n^4/16 - n^2.
#include <stdio.h>
#include <string.h>
#include <stdint.h>
int n; uint32_t adj[32];
void parse(char*s){n=s[0]-63;memset(adj,0,sizeof adj);int p=1,val=0,cnt=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(!cnt){val=s[p++]-63;cnt=6;}cnt--;if((val>>cnt)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}}}
int main(){char line[256]; long long best=-1, bestnonKB=-1; long long tot=0; int bad=0; double n4;
 while(fgets(line,256,stdin)){line[strcspn(line,"\n")]=0;parse(line);tot++;
  long long m=0,S2=0; int d[32]; for(int i=0;i<n;i++){d[i]=__builtin_popcount(adj[i]); m+=d[i]; S2+=d[i]*d[i];} m/=2;
  long long sig=(long long)n*S2-4*m*m;
  // bipartite? 2-colour
  int col[32]; for(int i=0;i<n;i++)col[i]=-1; col[0]=0; int q[32],h=0,t=0; q[t++]=0; int bip=1;
  while(h<t){int u=q[h++]; for(int v=0;v<n;v++) if(adj[u]>>v&1){ if(col[v]<0){col[v]=1-col[u];q[t++]=v;} else if(col[v]==col[u]) bip=0; }}
  int a=0; for(int i=0;i<n;i++) a+=col[i]==0; int complete = bip && m==(long long)a*(n-a);
  if(sig>best) best=sig;
  if(!complete && sig>bestnonKB) bestnonKB=sig;
  n4=(double)n*n*n*n/16.0;
  if(bip && !complete && sig > n4-(double)n*(n-2)+1e-9) bad++;
  if(!bip && sig > n4-(double)n*n+1e-9) bad++;
 }
 long long bestKB=-1; for(int a=1;a<n;a++){long long b=n-a,v=a*b*(b-a)*(b-a); if(v>bestKB)bestKB=v;}
 printf("n %d graphs %lld max %lld bestKB %lld best_non_complete_bipartite %lld boundfails %d %s\n",n,tot,best,bestKB,bestnonKB,bad, best==bestKB && bestnonKB<bestKB?"OK":"CHECK");}
