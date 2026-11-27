// Gupta (arXiv 2606.15761) Conjecture 1: connected G with max degree <= 4 has mu*(G) <= H(G).
// mu* = minimum maximal matching size; H = sum_{uv in E} 2/(d_u+d_v).
// Input: graph6 lines. Output: stats per run; writes counterexamples (mu* > H) and near-tight graphs.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MX 32
int n, m; uint32_t A[MX]; int eu[200], ev[200]; int deg[MX];
int best;
// DFS: matched = set of matched vertices; size = edges used. Find first edge with both ends unmatched.
static void dfs(uint32_t matched, int size){
  if(size >= best) return;
  int e;
  for(e=0;e<m;e++) if(!((matched>>eu[e])&1) && !((matched>>ev[e])&1)) break;
  if(e==m){ best=size; return; }
  if(size+1 >= best) return;
  int u=eu[e], v=ev[e];
  // one of u,v must be matched: branch on partner of u (any unmatched nbr), then partner of v (unmatched nbr != u)
  uint32_t fu = A[u] & ~matched;
  while(fu){ int w=__builtin_ctz(fu); fu&=fu-1; dfs(matched|(1u<<u)|(1u<<w), size+1); if(size+1>=best) return; }
  uint32_t fv = A[v] & ~matched & ~(1u<<u);
  while(fv){ int w=__builtin_ctz(fv); fv&=fv-1; dfs(matched|(1u<<v)|(1u<<w), size+1); if(size+1>=best) return; }
}
static int parse(const char*s){
  n = s[0]-63; memset(A,0,sizeof A); int k=0, bit=0; const char*p=s+1; int x=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit==0){ x=*p++-63; bit=6; } bit--; if((x>>bit)&1){ A[i]|=1u<<j; A[j]|=1u<<i; } }
  m=0; for(int i=0;i<n;i++){ deg[i]=__builtin_popcount(A[i]); for(int j=i+1;j<n;j++) if((A[i]>>j)&1){ eu[m]=i; ev[m]=j; m++; } }
  (void)k; return n;
}
int main(int argc,char**argv){
  FILE*out = fopen(argv[1],"w"); char line[256]; long cnt=0, cex=0, eq=0;
  double bestratio=0; char bestg[256]=""; long Hmax840=0;
  while(fgets(line,sizeof line,stdin)){
    line[strcspn(line,"\r\n")]=0; if(!line[0]) continue; parse(line); cnt++;
    if(m==0) continue;
    long H840=0; for(int e=0;e<m;e++) H840 += 1680/(deg[eu[e]]+deg[ev[e]]);
    // mu* exactly: greedy upper bound n/2+1 then DFS
    best = n/2+1; dfs(0,0);
    long mu840 = (long)best*840;
    double r = (double)best*840.0/H840;
    if(r>bestratio){ bestratio=r; strcpy(bestg,line); }
    if(mu840 > H840){ cex++; fprintf(out,"CEX mu=%d H=%ld/840 %s\n",best,H840,line); }
    else if(mu840 == H840){ eq++; fprintf(out,"EQ mu=%d H=%ld/840 %s\n",best,H840,line); }
  }
  printf("graphs %ld counterexamples %ld equality %ld max_ratio %.6f (%s)\n",cnt,cex,eq,bestratio,bestg);
  fclose(out); return 0;
}
