// exact minimum maximal matching (= edge domination number) for n<=32 via branch and bound
#include <stdint.h>
typedef uint32_t U;
static int NN; static U ADJ[32]; static int EU[200],EV[200],NE; static int BEST;
static int popc(U x){return __builtin_popcount(x);}
// lower bound: greedy induced matching among undominated edges (both endpoints unmatched)
static int lb(U matched){ U used=0; int c=0;
  for(int e=0;e<NE;e++){int u=EU[e],v=EV[e]; if((matched>>u&1)||(matched>>v&1)) continue;
    U nb=(1u<<u)|(1u<<v)|ADJ[u]|ADJ[v]; if(used & ((1u<<u)|(1u<<v))) continue;
    // need: no chosen edge within distance 1: chosen edges' closed nbhd 'used' must not contain u or v
    c++; used|=nb; }
  return c;}
static void rec(U matched,int sz){
  if(sz>=BEST) return;
  int e0=-1; for(int e=0;e<NE;e++){ if(!(matched>>EU[e]&1) && !(matched>>EV[e]&1)){e0=e;break;} }
  if(e0<0){BEST=sz;return;}
  if(sz+lb(matched)>=BEST) return;
  int u=EU[e0],v=EV[e0];
  // must add a matching edge covering u or v; endpoints unmatched
  // branch: (u,v) first
  rec(matched|(1u<<u)|(1u<<v),sz+1);
  for(int x=0;x<NN;x++) if((ADJ[u]>>x&1) && x!=v && !(matched>>x&1)) rec(matched|(1u<<u)|(1u<<x),sz+1);
  for(int y=0;y<NN;y++) if((ADJ[v]>>y&1) && y!=u && !(matched>>y&1)) rec(matched|(1u<<v)|(1u<<y),sz+1);
}
static int mustar(int n, U*adj){ NN=n; NE=0; for(int i=0;i<n;i++){ADJ[i]=adj[i]; for(int j=i+1;j<n;j++) if(adj[i]>>j&1){EU[NE]=i;EV[NE]=j;NE++;}}
  BEST=n/2+1; rec(0,0); return BEST;}
