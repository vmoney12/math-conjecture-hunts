/* graph6 in (n<=12). Output: a_1 .. a_n = number of partitions of V into k nonempty independent sets.
   P(G,q) = sum_k a_k q(q-1)...(q-k+1). */
#include <stdio.h>
#include <string.h>
static int n; static unsigned adj[16]; static unsigned char ind[1<<14]; static long long f[15][1<<14];
static int parse(const char*s){int i=0; n=s[i++]-63; if(n>14) return -1; memset(adj,0,sizeof adj); int bit=0,c=0;
 for(int j=1;j<n;j++) for(int a=0;a<j;a++){ if(bit==0){c=s[i++]-63;bit=6;} bit--; if((c>>bit)&1){adj[a]|=1u<<j;adj[j]|=1u<<a;} } return 0;}
int main(){ char line[256]; while(fgets(line,sizeof line,stdin)){ int L=strlen(line); while(L&&(line[L-1]=='\n'||line[L-1]=='\r')) line[--L]=0; if(!L||parse(line)) continue;
  int N=1<<n; ind[0]=1; for(int S=1;S<N;S++){ int v=__builtin_ctz(S); int R=S&~(1u<<v); ind[S]= ind[R] && !(adj[v]&R); }
  for(int k=0;k<=n;k++) for(int S=0;S<N;S++) f[k][S]=0; f[0][0]=1;
  for(int S=1;S<N;S++){ int v=__builtin_ctz(S); unsigned R=S&~(1u<<v);
    for(unsigned T=R;;T=(T-1)&R){ unsigned I=T|(1u<<v); if(ind[I]){ unsigned rest=S&~I; for(int k=1;k<=n;k++) f[k][S]+=f[k-1][rest]; } if(T==0) break; } }
  printf("%d",n); for(int k=1;k<=n;k++) printf(" %lld",f[k][N-1]); printf("\n"); } return 0; }
