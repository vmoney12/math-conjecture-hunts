// Independent check for the f(7) construction on a cubic base graph with an automorphism.
// Usage: check7 base.adj base.act sol LMAX out_orient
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
  phi.resize(n); f=fopen(argv[2],"r"); for(int v=0;v<n;v++){ int a,b,c,d,e,g; if(fscanf(f,"%d %d %d %d %d %d",&phi[v],&a,&b,&c,&d,&e)!=6) return 1; } fclose(f);
  { vector<char> hit(n,0); for(int v=0;v<n;v++){ if(phi[v]<0||phi[v]>=n||hit[phi[v]]){puts("FAIL phi not bijective");return 1;} hit[phi[v]]=1; } }
  for(int v=0;v<n;v++){ set<int> s1,s2; for(int u:A[v]) s1.insert(phi[u]); for(int u:A[phi[v]]) s2.insert(u); if(s1!=s2){puts("FAIL phi not automorphism");return 1;} }
  vector<int> sol; f=fopen(argv[3],"r"); int x; while(fscanf(f,"%d",&x)==1) sol.push_back(x); fclose(f);
  LMAX=atoi(argv[4]);
  vector<int> orbit(n,-1), reps; zt.assign(n,-1);
  for(int v=0;v<n;v++) if(orbit[v]<0){ int r=reps.size(); reps.push_back(v); if(r>=(int)sol.size()||sol[r]<0||sol[r]>2){puts("FAIL sol");return 1;}
    zt[v]=A[v][sol[r]]; int w=v; orbit[w]=r; while(true){ int nw=phi[w], nz=phi[zt[w]]; if(nw==v){ if(nz!=zt[v]){puts("FAIL orientation does not close");return 1;} break; }
      if(orbit[nw]>=0){puts("FAIL orbit");return 1;} orbit[nw]=r; zt[nw]=nz; w=nw; } }
  if(reps.size()!=sol.size()){printf("FAIL sol size %zu vs %zu orbits\n",sol.size(),reps.size());return 1;}
  for(int v=0;v<n;v++){ if(zt[v]!=A[v][0]&&zt[v]!=A[v][1]&&zt[v]!=A[v][2]){puts("FAIL z not neighbour");return 1;}
    if(phi[zt[v]]!=zt[phi[v]]){puts("FAIL not equivariant");return 1;} }
  printf("n %d, phi automorphism ok, %zu orbits, orientation ok\n",n,reps.size()); fflush(stdout);
  { FILE*g=fopen(argv[5],"w"); for(int v=0;v<n;v++){ int j=0; while(A[v][j]!=zt[v]) j++; fprintf(g,"%d\n",j);} fclose(g); }
  dist_.assign(n,0); stampv.assign(n,0); onpath.assign(n,0); int H=LMAX/2+1;
  for(size_t ri=0; ri<reps.size(); ri++){ int r=reps[ri]; curR=r; stamp++;
    deque<int> q; q.push_back(r); stampv[r]=stamp; dist_[r]=0;
    while(!q.empty()){ int u=q.front(); q.pop_front(); if(dist_[u]>=H) continue; for(int w:A[u]) if(stampv[w]!=stamp){stampv[w]=stamp; dist_[w]=dist_[u]+1; q.push_back(w);} }
    path.assign(1,r); onpath[r]=1; dfs(r,0); onpath[r]=0;
    if(ri%500==0){ fprintf(stderr,"rep %zu/%zu\n",ri,reps.size()); } }
  for(int L=3;L<=LMAX;L++) if(cnt[L]) printf("cycles of length %d through reps: %lld\n",L,cnt[L]);
  printf("violations %lld, min slack %lld\n",bad,minslack); puts(bad?"FAIL":"PASS"); return bad?1:0; }
