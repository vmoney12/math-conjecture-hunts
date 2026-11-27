/* Beaton-Brown Conj 5.2 on trees: some vertex v has avd(T-v) < avd(T) and some edge e has avd(T) < avd(T-e),
   where avd is the average size of a dominating set. Exact rational comparisons. Reads sparse6 from gentreeg. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 40
typedef long long ll; typedef __int128 LL;
static int n, adj[MAXN][MAXN], deg[MAXN];
static int parse_s6(char*s){
  if(s[0]!=':') return 0; s++; int N=s[0]-63; s++; int k=0; while((1<<k)<N) k++;
  int v=0, bits=0, cur=0, pos=0; memset(deg,0,sizeof deg); n=N;
  int len=strlen(s); while(len>0&&(s[len-1]=='\n'||s[len-1]=='\r')) len--;
  #define NEXTBIT() ( (bits==0? (pos<len? (cur=s[pos++]-63,bits=6,1):(bits=-1,0)) :1), bits<0?-1:((cur>>(--bits))&1) )
  while(1){ int b=NEXTBIT(); if(b<0) break; int x=0; for(int i=0;i<k;i++){ int c=NEXTBIT(); if(c<0){x=-1;break;} x=(x<<1)|c; } if(x<0) break;
    if(b) v++; if(x>v) v=x; else { if(v>=N) break; adj[x][deg[x]++]=v; adj[v][deg[v]++]=x; } }
  return 1; }
typedef struct { ll a, s; } P;            /* count, total size */
static P mul(P x,P y){ P r={x.a*y.a, x.s*y.a+y.s*x.a}; return r; }
static P add(P x,P y){ P r={x.a+y.a, x.s+y.s}; return r; }
static P sub(P x,P y){ P r={x.a-y.a, x.s-y.s}; return r; }
static P one={1,0};
/* dominating sets of the component containing r, avoiding vertex 'ban' and edge (bu,bv) */
static int ban, bu, bv;
static P A[MAXN], B[MAXN], C[MAXN];
static void dfs(int v,int p){
  P all=one, ab=one, bb=one;
  for(int i=0;i<deg[v];i++){ int w=adj[v][i]; if(w==p||w==ban) continue; if((v==bu&&w==bv)||(v==bv&&w==bu)) continue;
    dfs(w,v); all=mul(all,add(add(A[w],B[w]),C[w])); ab=mul(ab,add(A[w],B[w])); bb=mul(bb,B[w]); }
  A[v]=all; A[v].s+=A[v].a;   /* times x */
  C[v]=bb; B[v]=sub(ab,bb); }
static P comp(int r){ dfs(r,-1); return add(A[r],B[r]); }
int main(){
  char line[4096]; ll cnt=0, failv=0, faile=0;
  long double worstv=-1e9, worste=-1e9; char wv[4096]="", we[4096]="";
  while(fgets(line,sizeof line,stdin)){
    if(!parse_s6(line)) continue; cnt++; line[strcspn(line,"\n")]=0;
    ban=-1; bu=bv=-1; P T=comp(0);
    /* vertex deletions: avd(T-v) = sum over components S_i/N_i ; want some v with avd(T-v) < S/N */
    int okv=0; long double bestv=1e9;
    for(int v=0;v<n && (getenv("DBG")||!okv);v++){
      ban=v; LL num=0, den=1;  /* running sum as fraction num/den */
      for(int i=0;i<deg[v];i++){ int w=adj[v][i]; P c=comp(w); num=num*c.a+(LL)c.s*den; den*=c.a; }
      /* compare num/den < T.s/T.a */
      LL lhs=num*T.a, rhs=(LL)T.s*den;
      if(lhs<rhs) okv=1;
      long double diff=(long double)num/den-(long double)T.s/T.a; if(diff<bestv) bestv=diff;
    }
    ban=-1;
    int oke=0; long double beste=-1e9;
    for(int u=0;u<n && (getenv("DBG")||!oke);u++) for(int i=0;i<deg[u] && (getenv("DBG")||!oke);i++){ int w=adj[u][i]; if(w<u) continue;
      bu=u; bv=w; P c1=comp(u), c2=comp(w);
      LL num=(LL)c1.s*c2.a+(LL)c2.s*c1.a, den=(LL)c1.a*c2.a;
      if(num*T.a > (LL)T.s*den) oke=1;
      long double diff=(long double)num/den-(long double)T.s/T.a; if(diff>beste) beste=diff; }
    bu=bv=-1;
    if(getenv("DBG")) printf("%s %.12Lf %.12Le %.12Le\n",line,(long double)T.s/T.a,bestv,beste);
    if(!okv){ failv++; if(failv<=5) printf("VERTEX FAIL %s\n",line); }
    if(!oke){ faile++; if(faile<=5) printf("EDGE FAIL %s best %.6Le\n",line,beste); }
  }
  printf("trees %lld vertex-fails %lld edge-fails %lld\n",cnt,failv,faile);
}
