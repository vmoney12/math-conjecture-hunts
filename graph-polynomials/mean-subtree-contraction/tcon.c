/* Cambie-Jooken-Wagner Conj 1.6 on trees: contracting any edge lowers the mean subtree order by >= 1/3,
   with equality only for paths. Reads sparse6/graph6 trees from nauty-gentreeg. Prints the minimum drop. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 40
typedef long long ll; typedef __int128 LL;
static int n, adj[MAXN][MAXN], deg[MAXN];
static int parse_s6(char*s){ /* sparse6 for n<=62 */
  if(s[0]!=':') return 0; s++; int N=s[0]-63; s++; int k=0; while((1<<k)<N) k++;
  int v=0; int bits=0, cur=0, pos=0; memset(deg,0,sizeof deg); n=N;
  int len=strlen(s); while(len>0&&(s[len-1]=='\n'||s[len-1]=='\r')) len--;
  #define NEXTBIT() ( (bits==0? (pos<len? (cur=s[pos++]-63,bits=6,1):(bits=-1,0)) :1), bits<0?-1:((cur>>(--bits))&1) )
  while(1){ int b=NEXTBIT(); if(b<0) break; int x=0; for(int i=0;i<k;i++){ int c=NEXTBIT(); if(c<0){x=-1;break;} x=(x<<1)|c; } if(x<0) break;
    if(b) v++; if(x>v) v=x; else { if(v>=N) break; adj[x][deg[x]++]=v; adj[v][deg[v]++]=x; } }
  return 1; }
/* subtree count and total size for a tree given by adjacency (ad, dg) on nn vertices */
static void stats(int nn, int ad[][MAXN], int *dg, ll *N, ll *S){
  int order[MAXN], par[MAXN], head=0, tail=0; ll A[MAXN], Sz[MAXN];
  order[tail++]=0; par[0]=-1;
  while(head<tail){ int v=order[head++]; for(int i=0;i<dg[v];i++){ int w=ad[v][i]; if(w!=par[v]){ par[w]=v; order[tail++]=w; } } }
  ll tN=0,tS=0;
  for(int i=nn-1;i>=0;i--){ int v=order[i]; ll a=1,s=0;
    for(int j=0;j<dg[v];j++){ int w=ad[v][j]; if(w==par[v]) continue; ll a2=1+A[w], s2=Sz[w]; s=s*a2+s2*a; a=a*a2; }
    A[v]=a; Sz[v]=s+a; tN+=A[v]; tS+=Sz[v]; }
  *N=tN; *S=tS; }
int main(){
  char line[4096]; ll cnt=0; int bestset=0; LL bnum=0, bden=1; char bestline[4096]="";
  ll eqcount=0, eqnonpath=0, fails=0;
  static int ad2[MAXN][MAXN]; int dg2[MAXN];
  while(fgets(line,sizeof line,stdin)){
    if(!parse_s6(line)) continue; cnt++;
    ll N,S; stats(n,adj,deg,&N,&S);
    int ispath=1; for(int v=0;v<n;v++) if(deg[v]>2) ispath=0;
    for(int u=0;u<n;u++) for(int i=0;i<deg[u];i++){ int v=adj[u][i]; if(v<u) continue;
      /* contract uv: map v -> u, vertices > v shift down */
      int mp[MAXN]; for(int x=0;x<n;x++) mp[x]= (x==v)? (u<v?u:u-1) : (x<v? x : x-1);
      for(int x=0;x<n-1;x++) dg2[x]=0;
      for(int x=0;x<n;x++) for(int j=0;j<deg[x];j++){ int y=adj[x][j]; if(x<y && !((x==u&&y==v)||(x==v&&y==u))){ int a=mp[x], b=mp[y]; ad2[a][dg2[a]++]=b; ad2[b][dg2[b]++]=a; } }
      ll N2,S2; stats(n-1,ad2,dg2,&N2,&S2);
      /* drop = S/N - S2/N2 ; compare with 1/3 : D = 3(S*N2 - S2*N) - N*N2 */
      LL num=(LL)3*((LL)S*N2-(LL)S2*N)-(LL)N*N2, den=(LL)3*N*N2; /* drop-1/3 = num/den */
      if(num<0){ fails++; if(fails<=5) printf("FAIL %s edge %d %d\n",strtok(strdup(line),"\n"),u,v); }
      if(num==0){ eqcount++; if(!ispath){ eqnonpath++; if(eqnonpath<=5) printf("EQUALITY nonpath %s edge %d %d\n",strtok(strdup(line),"\n"),u,v);} }
      if(!ispath && (!bestset || num*bden < bnum*den)){ bestset=1; bnum=num; bden=den; strcpy(bestline,line); bestline[strcspn(bestline,"\n")]=0; }
    }
  }
  printf("trees %lld fails %lld equalities %lld (nonpath %lld) min over non-paths of drop-1/3 = %.6e at %s\n",cnt,fails,eqcount,eqnonpath,(double)bnum/(double)bden,bestline);
}
