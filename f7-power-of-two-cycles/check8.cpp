// Independent check for the f(7) construction on a cubic base graph with an automorphism.
// Usage: check8 base.adj gens orient LMAX
//  base.adj: n, then 3 neighbours per line. base.act: first column = automorphism phi(v).
//  sol: one value per orbit of phi (orbits taken in order of their smallest vertex),
//       the index (0,1,2) into adj[rep] of the base edge attached to z at the orbit's smallest vertex.
// Checks: cubic simple graph; phi is an automorphism; orientation z extends equivariantly and closes up;
// every cycle of length <= LMAX through an orbit representative has off >= 65 - 2*len,
// where off = number of cycle vertices whose z-edge is the edge the cycle does not use.
#include <bits/stdc++.h>
using namespace std;
int n; vector<array<int,3>> A; vector<int> phi, zt, dist_, stampv, onpath; int LMAX, curR, stamp=0;
long long cnt[64], bad=0, minslack=1<<30; vector<int> path;
void dfs(int x,int d){ // path has d edges, ends at x
  for(int t=0;t<3;t++){ int w=A[x][t];
    if(w==curR){ if(d+1>=3 && path[1]<path[d]){ int L=d+1, off=0;
        for(int i=0;i<L;i++){ int v=path[i], a=path[(i+L-1)%L], b=path[(i+1)%L]; if(zt[v]!=a && zt[v]!=b) off++; }
        cnt[L]++; int need=65-2*L; if(off-need<minslack) minslack=off-need; if(off<need) bad++; } continue; }
    if(onpath[w]) continue; int dw = (stampv[w]==stamp)? dist_[w] : 1000; if(d+1+dw>LMAX) continue;
    onpath[w]=1; path.push_back(w); dfs(w,d+1); path.pop_back(); onpath[w]=0; } }
int main(int argc,char**argv){ FILE*f=fopen(argv[1],"r"); if(fscanf(f,"%d",&n)!=1) return 1; A.resize(n);
  for(int v=0;v<n;v++) for(int i=0;i<3;i++) if(fscanf(f,"%d",&A[v][i])!=1) return 1; fclose(f);
  for(int v=0;v<n;v++){ auto a=A[v]; if(a[0]==a[1]||a[0]==a[2]||a[1]==a[2]) {puts("FAIL multi");return 1;}
    for(int u:a){ if(u==v||u<0||u>=n){puts("FAIL loop/range");return 1;} if(A[u][0]!=v&&A[u][1]!=v&&A[u][2]!=v){puts("FAIL asym");return 1;} } }
  // argv[2]: generator permutations (NG blocks of n lines); argv[3]: full orientation (index into adj per vertex)
  vector<vector<int>> gens; { f=fopen(argv[2],"r"); vector<int> all; int x; while(fscanf(f,"%d",&x)==1) all.push_back(x); fclose(f);
    if(all.size()%n){puts("FAIL gens size");return 1;} for(size_t g=0; g<all.size()/n; g++) gens.push_back(vector<int>(all.begin()+g*n, all.begin()+(g+1)*n)); }
  zt.assign(n,-1); { f=fopen(argv[3],"r"); for(int v=0;v<n;v++){ int j; if(fscanf(f,"%d",&j)!=1||j<0||j>2){puts("FAIL orient");return 1;} zt[v]=A[v][j]; } fclose(f); }
  LMAX=atoi(argv[4]);
  for(auto&ph:gens){ vector<char> hit(n,0); for(int v=0;v<n;v++){ if(ph[v]<0||ph[v]>=n||hit[ph[v]]){puts("FAIL gen not bijective");return 1;} hit[ph[v]]=1; }
    for(int v=0;v<n;v++){ set<int> s1,s2; for(int u:A[v]) s1.insert(ph[u]); for(int u:A[ph[v]]) s2.insert(u); if(s1!=s2){puts("FAIL gen not automorphism");return 1;}
      if(ph[zt[v]]!=zt[ph[v]]){puts("FAIL orientation not invariant");return 1;} } }
  vector<int> orbit(n,-1), reps; for(int v=0;v<n;v++) if(orbit[v]<0){ int r=reps.size(); reps.push_back(v); orbit[v]=r; deque<int> q; q.push_back(v);
      while(!q.empty()){ int w=q.front(); q.pop_front(); for(auto&ph:gens){ int x=ph[w]; if(orbit[x]<0){orbit[x]=r; q.push_back(x);} } } }
  printf("n %d, %zu generators are automorphisms preserving the orientation, %zu orbits\n",n,gens.size(),reps.size()); fflush(stdout);
  dist_.assign(n,0); stampv.assign(n,0); onpath.assign(n,0); int H=LMAX/2+1;
  for(size_t ri=0; ri<reps.size(); ri++){ int r=reps[ri]; curR=r; stamp++;
    deque<int> q; q.push_back(r); stampv[r]=stamp; dist_[r]=0;
    while(!q.empty()){ int u=q.front(); q.pop_front(); if(dist_[u]>=H) continue; for(int w:A[u]) if(stampv[w]!=stamp){stampv[w]=stamp; dist_[w]=dist_[u]+1; q.push_back(w);} }
    path.assign(1,r); onpath[r]=1; dfs(r,0); onpath[r]=0;
    if(ri%500==0){ fprintf(stderr,"rep %zu/%zu\n",ri,reps.size()); } }
  for(int L=3;L<=LMAX;L++) if(cnt[L]) printf("cycles of length %d through reps: %lld\n",L,cnt[L]);
  printf("violations %lld, min slack %lld\n",bad,minslack); puts(bad?"FAIL":"PASS"); return bad?1:0; }
