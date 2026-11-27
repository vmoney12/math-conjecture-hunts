// Balanced digraphs -> symmetrized Laplacian = Laplacian of weighted graph H
// (weight 1 for a 2-cycle, 1/2 for a single arc; single arcs form an even subgraph).
// Enumerates support graph G (graph6 from geng, all graphs) and every even subgraph
// of G (Gray code over a cycle-space basis). Tests Barrett et al. 2206.15410 Conj 6.1, 6.2, 6.3, 6.6.
// mode 0: eigen for every pattern; mode 1: only 6.1/6.2 (prune dmax-dmin>1/2).
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int n,m; int eu[64],ev[64];
long long cntPat=0,cntEig=0,viol61=0,cnt1=0,viol62=0,cnt0=0,cnt0nontour=0,app63=0,viol63=0,viol66=0;
double minsp=1e9; string minspG; double minslack=1e9; string minslackG;
vector<string> ex61,ex62,ex63,ex66,ex1;
string desc(const string&g6, unsigned long long h){ string s=g6+" half:"; for(int e=0;e<m;e++) if(h>>e&1){s+=" "+to_string(eu[e])+"-"+to_string(ev[e]);} return s;}
int main(int argc,char**argv){
  int mode=argc>1?atoi(argv[1]):0;
  string line;
  while(getline(cin,line)){
    if(line.empty())continue;
    // parse graph6
    const char*p=line.c_str(); n=p[0]-63; int k=0; int bit=0; vector<int> bits;
    for(size_t i=1;i<line.size();i++){int v=line[i]-63; for(int b=5;b>=0;b--) bits.push_back((v>>b)&1);}
    m=0; int idx=0; vector<vector<int>> adj(n);
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bits[idx++]){eu[m]=i;ev[m]=j;adj[i].push_back(m);adj[j].push_back(m);m++;}}
    // spanning forest by BFS, record tree edges
    vector<int> par(n,-1),pe(n,-1),dep(n,0); vector<bool> vis(n,false); vector<bool> tree(m,false);
    int comps=0;
    for(int s=0;s<n;s++) if(!vis[s]){comps++; queue<int>q;q.push(s);vis[s]=true;
      while(!q.empty()){int u=q.front();q.pop(); for(int e:adj[u]){int w=eu[e]==u?ev[e]:eu[e]; if(!vis[w]){vis[w]=true;par[w]=u;pe[w]=e;dep[w]=dep[u]+1;tree[e]=true;q.push(w);}}}}
    vector<unsigned long long> basis;
    for(int e=0;e<m;e++) if(!tree[e]){ unsigned long long c=1ULL<<e; int a=eu[e],b=ev[e];
        while(a!=b){ if(dep[a]>=dep[b]){c^=1ULL<<pe[a]; a=par[a];} else {c^=1ULL<<pe[b]; b=par[b];} }
        basis.push_back(c);}
    int dim=basis.size();
    int deg[64]; for(int i=0;i<n;i++) deg[i]=adj[i].size();
    int hdeg[64]; for(int i=0;i<n;i++) hdeg[i]=0;
    unsigned long long h=0;
    unsigned long long total=1ULL<<dim;
    Eigen::MatrixXd L(n,n);
    for(unsigned long long t=0;t<total;t++){
      if(t>0){ int j=__builtin_ctzll(t); unsigned long long c=basis[j];
        for(unsigned long long cc=c; cc; cc&=cc-1){int e=__builtin_ctzll(cc); int d=(h>>e&1)?-1:1; hdeg[eu[e]]+=d; hdeg[ev[e]]+=d;}
        h^=c; }
      cntPat++;
      // weighted degrees times 2
      int dmax2=-1,dmin2=1<<30; for(int i=0;i<n;i++){int d2=2*deg[i]-hdeg[i]; dmax2=max(dmax2,d2); dmin2=min(dmin2,d2);}
      bool need61 = (dmax2-dmin2<=1);
      bool need63 = (dmax2 >= n-1) && (dmin2 <= n-1);
      if(mode==1 && !need61) continue;
      if(!need61 && !need63) continue;
      cntEig++;
      L.setZero();
      for(int e=0;e<m;e++){double w=(h>>e&1)?0.5:1.0; int a=eu[e],b=ev[e]; L(a,a)+=w;L(b,b)+=w;L(a,b)-=w;L(b,a)-=w;}
      Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(L,Eigen::EigenvaluesOnly);
      auto ev_=es.eigenvalues(); double x=ev_(1), beta=ev_(n-1); double sp=beta-x; double y=n-beta;
      if(need61){
        if(sp>1e-9 && sp<minsp){minsp=sp; minspG=desc(line,h);}
        if(sp>1e-9 && sp<1-1e-9){viol61++; if(ex61.size()<10) ex61.push_back(desc(line,h));}
        if(fabs(sp-1)<1e-9){cnt1++; bool ok=(n%2==0)&&(dmax2==dmin2)&&(dmax2==n-2||dmax2==n);
          if(!ok){viol62++; if(ex62.size()<20) ex62.push_back(desc(line,h)+" d2max="+to_string(dmax2)+" d2min="+to_string(dmin2));}
          else if(ex1.size()<5) ex1.push_back(desc(line,h));}
        if(sp<=1e-9){cnt0++; bool tour=(m==n*(n-1)/2)&&(__builtin_popcountll(h)==m); if(!tour) cnt0nontour++;}
      }
      if(mode==0 && x<=1+1e-12 && y<=1+1e-12){ app63++;
        double slack=x*y*(2-x*y)-n*(1-x)*(1-y)*(n-2-x-y);
        if(slack<minslack){minslack=slack;minslackG=desc(line,h)+" x="+to_string(x)+" y="+to_string(y);}
        if(slack<-1e-9){viol63++; bool z=(x<1e-9)||(y<1e-9); if(!z){viol66++; if(ex66.size()<20){char buf[100];snprintf(buf,100," x=%.12f y=%.12f slack=%.3e",x,y,slack); ex66.push_back(desc(line,h)+buf);}}
          else if(ex63.size()<10){char buf[100];snprintf(buf,100," x=%.12f y=%.12f slack=%.3e",x,y,slack); ex63.push_back(desc(line,h)+buf);} }
      }
    }
  }
  printf("n=%d patterns=%lld eigen=%lld\n",n,cntPat,cntEig);
  printf("Conj6.1: min positive sp=%.12f at %s ; violations (0<sp<1)=%lld\n",minsp,minspG.c_str(),viol61);
  for(auto&s:ex61) printf("  6.1 ex: %s\n",s.c_str());
  printf("sp=0 patterns=%lld (not a tournament: %lld)\n",cnt0,cnt0nontour);
  printf("Conj6.2 sp=1 patterns=%lld violations=%lld\n",cnt1,viol62);
  for(auto&s:ex1) printf("  sp=1 ok ex: %s\n",s.c_str());
  for(auto&s:ex62) printf("  6.2 ex: %s\n",s.c_str());
  if(mode==0){printf("Conj6.3 applicable=%lld violations=%lld minslack=%.6e at %s\n",app63,viol63,minslack,minslackG.c_str());
    for(auto&s:ex63) printf("  6.3 ex (x or y = 0): %s\n",s.c_str());
    printf("Conj6.6 violations (x,y>0)=%lld\n",viol66); for(auto&s:ex66) printf("  6.6 ex: %s\n",s.c_str());}
}
