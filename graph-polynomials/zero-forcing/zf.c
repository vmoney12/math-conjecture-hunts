/* Zero forcing polynomial counts z(G;i) for graph6 (or sparse6) input, n<=24.
   Flags: non-unimodal sequences; any i with z(G;i) > z(P_n;i) (Boyer et al. Conj 2).
   Prints summary to stderr. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t u32;
static int n; static u32 adj[32];
static int parse_g6(const char*s){int i=0; n=s[i++]-63; if(n>24) return -1; memset(adj,0,sizeof adj); int bit=0,c=0;
 for(int j=1;j<n;j++) for(int a=0;a<j;a++){ if(bit==0){c=s[i++]-63;bit=6;} bit--; if((c>>bit)&1){adj[a]|=1u<<j;adj[j]|=1u<<a;} } return 0;}
static int parse_s6(const char*s){ int i=1; n=s[i++]-63; if(n>24) return -1; int k=0; while((1<<k)<n) k++;
  memset(adj,0,sizeof adj); int v=0,cur=0,bits=0;
  for(;;){ if(bits==0){ if(!s[i]) break; cur=s[i++]-63; bits=6; } bits--; int b=(cur>>bits)&1; int x=0,ok=1;
    for(int j=0;j<k;j++){ if(bits==0){ if(!s[i]){ok=0;break;} cur=s[i++]-63; bits=6; } bits--; x=(x<<1)|((cur>>bits)&1); }
    if(!ok) break; if(b) v++; if(v>=n) break; if(x>v) v=x; else { adj[x]|=1u<<v; adj[v]|=1u<<x; } } return 0; }
static unsigned char *F;
static int closure_full(u32 S, u32 full){
  u32 blue=S; int ch=1;
  while(ch){ ch=0; u32 b=blue; while(b){ int u=__builtin_ctz(b); b&=b-1; u32 w=adj[u]&~blue; if(w && !(w&(w-1))){ blue|=w; ch=1; } } }
  return blue==full; }
static void counts(long long *z){
  u32 N=1u<<n, full=N-1; for(int i=0;i<=n;i++) z[i]=0;
  for(u32 S=0;S<N;S++){ int f=0; u32 t=S; while(t){ u32 lb=t&-t; t^=lb; if(F[S^lb]){f=1;break;} }
    if(!f) f=closure_full(S,full); F[S]=f; if(f) z[__builtin_popcount(S)]++; } }
int main(){ char line[4096]; F=malloc(1u<<24);
  long long zp[32][33]; /* path counts */
  for(int m=1;m<=24;m++){ n=m; memset(adj,0,sizeof adj); for(int i=0;i+1<m;i++){ adj[i]|=1u<<(i+1); adj[i+1]|=1u<<i; } if(m<=22) counts(zp[m]); }
  long long cnt=0, nonuni=0, beat=0;
  while(fgets(line,sizeof line,stdin)){ int L=strlen(line); while(L&&(line[L-1]=='\n'||line[L-1]=='\r')) line[--L]=0; if(!L) continue;
    if((line[0]==':'?parse_s6(line):parse_g6(line))) continue;
    long long z[33]; counts(z); cnt++;
    int i0=0; while(z[i0]==0) i0++; int peak=0, bad=0; for(int i=i0+1;i<=n;i++){ if(z[i]<z[i-1]) peak=1; else if(peak && z[i]>z[i-1]) bad=1; }
    int b2=0; if(n<=22) for(int i=1;i<=n;i++) if(z[i]>zp[n][i]) b2=1;
    if(bad||b2){ if(bad) nonuni++; if(b2) beat++; printf("%s%s %s",bad?"NONUNI":"",b2?"BEATPATH":"",line); for(int i=0;i<=n;i++) printf(" %lld",z[i]); printf("\n"); fflush(stdout); } }
  fprintf(stderr,"graphs %lld nonunimodal %lld beats_path %lld\n",cnt,nonuni,beat); return 0; }
