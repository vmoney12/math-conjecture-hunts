/* For each tree (sparse6 on stdin) evaluate the domination polynomial D(T,x) exactly (int128)
   at x = -1,-3,-4,...,-12 and report zeros. Also tallies count. */
#include <stdio.h>
#include <string.h>
#define MAXN 64
typedef __int128 i128;
static int n; static int adjl[MAXN][MAXN], deg[MAXN];
static int parse_s6(const char*s){
  if(s[0]!=':') return -1; int i=1; n=s[i++]-63; if(n>62||n<1) return -1;
  int k=0; while((1<<k)<n) k++;
  memset(deg,0,sizeof deg);
  int v=0; int cur=0, bits=0; int ne=0;
  for(;;){
    if(bits==0){ if(!s[i]||s[i]=='\n') break; cur=s[i++]-63; bits=6; }
    bits--; int b=(cur>>bits)&1;
    int x=0, ok=1;
    for(int j=0;j<k;j++){ if(bits==0){ if(!s[i]||s[i]=='\n'){ok=0;break;} cur=s[i++]-63; bits=6; } bits--; x=(x<<1)|((cur>>bits)&1); }
    if(!ok) break;
    if(b) v++;
    if(v>=n) break;
    if(x>v) v=x; else { if(x>=n) break; adjl[x][deg[x]++]=v; adjl[v][deg[v]++]=x; ne++; }
  }
  return ne;
}
static i128 A[MAXN],B[MAXN],C[MAXN]; static i128 X;
static void dfs(int v,int par){ i128 pa=1, pab=1, pb=1;
  for(int t=0;t<deg[v];t++){ int u=adjl[v][t]; if(u==par) continue; dfs(u,v);
    pa*= (A[u]+B[u]+C[u]); pab*=(A[u]+B[u]); pb*=B[u]; }
  A[v]=X*pa; C[v]=pb; B[v]=pab-pb; }
int main(){ char line[4096]; long long cnt=0; int xs[]={-1,-3,-4,-5,-6,-7,-8,-9,-10,-11,-12}; int nx=11; long long hits[11]={0};
  while(fgets(line,sizeof line,stdin)){ int Ls=strlen(line); while(Ls&&(line[Ls-1]=='\n'||line[Ls-1]=='\r')) line[--Ls]=0; if(!Ls) continue;
    int ne=parse_s6(line); if(ne!=n-1){ fprintf(stderr,"bad tree\n"); continue; } cnt++;
    for(int j=0;j<nx;j++){ X=xs[j]; dfs(0,-1); i128 D=A[0]+B[0]; if(D==0){ hits[j]++; printf("ROOT %d %s\n",xs[j],line); fflush(stdout);} } }
  fprintf(stderr,"trees %lld zeros:",cnt); for(int j=0;j<nx;j++) fprintf(stderr," %d:%lld",xs[j],hits[j]); fprintf(stderr,"\n"); return 0; }
