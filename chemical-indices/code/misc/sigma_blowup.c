// For each connected non-bipartite triangle-free H (graph6 on stdin), all blow-ups with part sizes x_i>=1 summing to n:
// part i is independent, parts i~j joined completely. sigma = n*S2 - 4m^2. Compare to best K_{a,n-a}.
#include <stdio.h>
#include <string.h>
#include <stdint.h>
int k; uint32_t adj[32]; int N0,N1; long long bestKB[400]; long long gbest[400]; char gbestH[400][64]; int gx[400][16];
void parse(char*s){k=s[0]-63;memset(adj,0,sizeof adj);int p=1,val=0,cnt=0;
 for(int j=1;j<k;j++)for(int i=0;i<j;i++){if(!cnt){val=s[p++]-63;cnt=6;}cnt--;if((val>>cnt)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}}}
int x[16]; char cur[64];
void rec(int i,int rem,int n){
 if(i==k-1){x[i]=rem; long long S2=0,m2=0; for(int a=0;a<k;a++){long long d=0; for(int b=0;b<k;b++) if(adj[a]>>b&1) d+=x[b]; S2+=x[a]*d*d; m2+=x[a]*d;}
  long long m=m2/2; long long sig=n*S2-4*m*m; if(sig>gbest[n]){gbest[n]=sig;strcpy(gbestH[n],cur);memcpy(gx[n],x,sizeof x);} return;}
 for(int v=1; v<=rem-(k-1-i); v++){x[i]=v; rec(i+1,rem-v,n);} }
int main(int argc,char**argv){sscanf(argv[1],"%d",&N0);sscanf(argv[2],"%d",&N1); char line[256];
 for(int n=0;n<400;n++){gbest[n]=-1; long long b=-1; for(int a=1;a<n;a++){long long c=n-a,v=(long long)a*c*(c-a)*(c-a); if(v>b)b=v;} bestKB[n]=b;}
 int cntH=0;
 while(fgets(line,256,stdin)){line[strcspn(line,"\n")]=0;parse(line);
  int col[32]; for(int i=0;i<k;i++)col[i]=-1; col[0]=0; int q[32],h=0,t=0; q[t++]=0; int bip=1;
  while(h<t){int u=q[h++]; for(int v=0;v<k;v++) if(adj[u]>>v&1){ if(col[v]<0){col[v]=1-col[u];q[t++]=v;} else if(col[v]==col[u]) bip=0; }}
  if(bip) continue;
  // twin-free (no two vertices with same neighbourhood): blow-up of twin graph is covered by smaller H
  int tw=0; for(int a=0;a<k;a++)for(int b=a+1;b<k;b++) if(adj[a]==adj[b]) tw=1; if(tw) continue;
  cntH++; strcpy(cur,line);
  for(int n=(N0>k?N0:k); n<=N1; n++) rec(0,n,n);
 }
 printf("H used %d\n",cntH);
 for(int n=N0;n<=N1;n++) if(gbest[n]>=0) printf("n %d best_nonbip_blowup %lld bestKB %lld ratio %.4f H %s x",n,gbest[n],bestKB[n],(double)gbest[n]/bestKB[n],gbestH[n]),({for(int i=0;i<16&&gx[n][i];i++)printf(" %d",gx[n][i]);}),printf(" %s\n",gbest[n]>=bestKB[n]?"BEATS":"");
}
