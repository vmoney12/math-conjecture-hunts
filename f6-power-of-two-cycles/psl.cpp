// Girth of cubic Cayley graphs on PSL(2,q) / PGL(2,q), q prime.
// usage: ./psl q mode(0=PSL,1=PGL) gmin
#include <bits/stdc++.h>
using namespace std;
int q, mode, gmin;
struct M { int a,b,c,d; };
int inv(int x){ int r=1,e=q-2; long long b=x; while(e){ if(e&1) r=r*b%q; b=b*b%q; e>>=1;} return r; }
M norm(M m){
  if(mode==1){ int s = m.a? inv(m.a): inv(m.b); m.a=m.a*s%q; m.b=m.b*s%q; m.c=m.c*s%q; m.d=m.d*s%q; return m; }
  int f = m.a? m.a: m.b; if(f > (q-1)/2){ m.a=(q-m.a)%q; m.b=(q-m.b)%q; m.c=(q-m.c)%q; m.d=(q-m.d)%q; } return m;
}
long key(M m){ return ((long)m.a*q+m.b)*q*q + (long)m.c*q + m.d; }
M mul(M x, M y){ return norm({(x.a*y.a+x.b*y.c)%q,(x.a*y.b+x.b*y.d)%q,(x.c*y.a+x.d*y.c)%q,(x.c*y.b+x.d*y.d)%q}); }
vector<M> el; unordered_map<long,int> idx; vector<vector<int>> mt;
vector<int> invidx_g;
int girth(const vector<int>& S, int cap, bool full, int& reached){
  vector<int> ik(S.size()); for(size_t a=0;a<S.size();a++){ ik[a]=-1; for(size_t b=0;b<S.size();b++) if(S[b]==invidx_g[S[a]]) ik[a]=b; }
  int n=el.size(); vector<int> dist(n,-1), par(n,-1), pe(n,-1); dist[0]=0; deque<int> Q{0}; int best=1e9; reached=1;
  while(!Q.empty()){ int u=Q.front(); Q.pop_front(); if(!full && 2*dist[u]+1>=best) break; if(!full && dist[u]*2>cap) break;
    for(int k=0;k<(int)S.size();k++){ int w=mt[u][S[k]]; if(w==par[u] && pe[u]>=0 && k==ik[pe[u]]) continue; // skip tree edge back
      if(dist[w]<0){ dist[w]=dist[u]+1; par[w]=u; pe[w]=k; Q.push_back(w); reached++; }
      else best=min(best, dist[u]+dist[w]+1); } }
  return best;
}
int main(int argc,char**argv){ q=atoi(argv[1]); mode=atoi(argv[2]); gmin=atoi(argv[3]);
  for(int a=0;a<q;a++)for(int b=0;b<q;b++)for(int c=0;c<q;c++)for(int d=0;d<q;d++){ int det=((a*d-b*c)%q+q)%q; if(mode==0 && det!=1) continue; if(mode==1 && det==0) continue;
    M m=norm({a,b,c,d}); long k=key(m); if(!idx.count(k)){ idx[k]=el.size(); el.push_back(m);} }
  int n=el.size(); // identity first
  { M I=norm({1,0,0,1}); int i0=idx[key(I)]; swap(el[0],el[i0]); idx.clear(); for(int i=0;i<n;i++) idx[key(el[i])]=i; }
  mt.assign(n, vector<int>(n));
  for(int i=0;i<n;i++) for(int j=0;j<n;j++) mt[i][j]=idx[key(mul(el[i],el[j]))];
  vector<int> invl, invidx(n); for(int i=0;i<n;i++){ for(int j=0;j<n;j++) if(mt[i][j]==0){invidx[i]=j;break;} if(i&&mt[i][i]==0) invl.push_back(i);} invidx_g=invidx;
  // involution classes up to conjugacy
  vector<int> cls(n,-1); vector<int> reps; for(int t: invl){ if(cls[t]>=0) continue; reps.push_back(t); for(int x=0;x<n;x++){ int c=mt[mt[x][t]][invidx[x]]; cls[c]=t; } }
  fprintf(stderr,"q=%d mode=%d |G|=%d involutions=%zu classes=%zu\n",q,mode,n,invl.size(),reps.size());
  map<int,int> hist;
  for(int t: reps){
    for(int g=1; g<n; g++){ if(mt[g][g]==0) continue; // g of order>2
      vector<int> S={t,g,invidx[g]}; int r; int gi=girth(S,40,false,r); hist[gi]++;
      if(gi>=gmin){ int r2; int gf=girth(S,999,true,r2); if(r2==n) printf("TG q=%d mode=%d n=%d girth=%d t=%d g=%d\n",q,mode,n,gf,t,g); }
    }
    for(int t2: invl) for(int t3: invl){ if(t2>=t3||t2==t||t3==t) continue; vector<int> S={t,t2,t3}; int r; int gi=girth(S,40,false,r); hist[-gi]++;
      if(gi>=gmin){ int r2; int gf=girth(S,999,true,r2); if(r2==n){ printf("TTT q=%d mode=%d n=%d girth=%d t=%d %d %d\n",q,mode,n,gf,t,t2,t3); char fn[100]; sprintf(fn,"g_pgl%d_%d_%d_%d.txt",q,t,t2,t3); FILE*f=fopen(fn,"w"); fprintf(f,"%d\n",n); for(int u=0;u<n;u++) fprintf(f,"%d %d %d\n",mt[u][t],mt[u][t2],mt[u][t3]); fclose(f);} } }
  }
  for(auto&p:hist) fprintf(stderr,"%d:%d ",p.first,p.second); fprintf(stderr,"\n");
}
