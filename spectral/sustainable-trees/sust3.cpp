// Sustainable trees (Bencs-van Dijk-Guo). Edge e sustainable iff exists non-edge f, T-e+f a tree, lambda1(T-e+f) >= lambda1(T).
// Uses Jacobs-Trevisan diagonalization to count eigenvalues > alpha in O(n).
#include <bits/stdc++.h>
using namespace std;
int n; vector<vector<int>> adj;
static double aval[64]; static int par[64], order_[64];
// count eigenvalues of tree (given by adjacency lists g) strictly greater than alpha
int countAbove(const vector<vector<int>>& g, double alpha){
  int N=g.size(); // BFS from 0
  int head=0,tail=0; order_[tail++]=0; par[0]=-1;
  while(head<tail){int v=order_[head++]; for(int w:g[v]) if(w!=par[v]){par[w]=v; order_[tail++]=w;}}
  static bool cut[64]; for(int i=0;i<N;i++){aval[i]=-alpha; cut[i]=false;}
  // process in reverse BFS order; children of v processed before v
  static double sumInv[64]; static int zeroChild[64];
  for(int i=0;i<N;i++){sumInv[i]=0; zeroChild[i]=-1;}
  for(int k=N-1;k>=0;k--){int v=order_[k];
    if(zeroChild[v]>=0){ aval[zeroChild[v]]=2; aval[v]=-0.5; cut[v]=true; }
    else aval[v]=-alpha - sumInv[v];
    int p=par[v]; if(p>=0 && !cut[v]){ if(aval[v]==0.0){ if(zeroChild[p]<0) zeroChild[p]=v; } else sumInv[p]+=1.0/aval[v]; }
  }
  int c=0; for(int i=0;i<N;i++) if(aval[i]>0) c++; return c;
}
double lambda1(const vector<vector<int>>& g){
  double lo=0, hi=g.size(); // lambda1 <= n
  for(int it=0;it<60;it++){double mid=(lo+hi)/2; if(countAbove(g,mid)>=1) lo=mid; else hi=mid;}
  return (lo+hi)/2;
}
bool readg6(const string& s){ int p=0; n=s[p++]-63; adj.assign(n,{}); int bit=0; int byte=0; int k=6;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(k==6){byte=s[p++]-63;k=0;} int b=(byte>>(5-k))&1; k++; if(b){adj[i].push_back(j);adj[j].push_back(i);} }
  return true; }
int main(int argc,char**argv){
  const double EPS=1e-9; string line; long long tot=0,sus=0; map<int,pair<long long,long long>> byDelta; // Delta -> (total, sustainable)
  int mode = argc>1? atoi(argv[1]) : 0; // mode 1: print graph6 of sustainable trees with Delta == n/2
  while(getline(cin,line)){ if(line.empty())continue; readg6(line); tot++;
    double L=lambda1(adj); double thr=L-EPS; int D=0; for(int v=0;v<n;v++) D=max(D,(int)adj[v].size());
    bool treeSus=true;
    // edges
    for(int u=0;u<n && treeSus;u++) for(int v:adj[u]) if(u<v){
      // remove edge uv, find component of u
      vector<int> comp(n,0); vector<int> st{u}; comp[u]=1; while(!st.empty()){int x=st.back();st.pop_back(); for(int y:adj[x]) if(!(x==u&&y==v) && !(x==v&&y==u) && !comp[y]){comp[y]=1; st.push_back(y);} }
      vector<vector<int>> g=adj; g[u].erase(find(g[u].begin(),g[u].end(),v)); g[v].erase(find(g[v].begin(),g[v].end(),u));
      bool ok=false;
      for(int a=0;a<n && !ok;a++) if(comp[a]) for(int b=0;b<n && !ok;b++) if(!comp[b]){ if(a==u&&b==v) continue;
        g[a].push_back(b); g[b].push_back(a);
        if(countAbove(g,thr)>=1) ok=true;
        g[a].pop_back(); g[b].pop_back(); }
      if(!ok){treeSus=false; break;}
    }
    auto &bd=byDelta[D]; bd.first++; if(mode==3) cout<<line<<" "<<(treeSus?1:0)<<"\n"; if(treeSus){bd.second++; sus++; if(mode==1 && 2*D==n) cout<<"S "<<line<<"\n"; if(mode==2 && 2*D>n) cout<<"BIG "<<line<<"\n";}
  }
  cout<<"n="<<n<<" trees="<<tot<<" sustainable="<<sus<<" alpha="<<setprecision(6)<<(double)sus/tot<<"\n";
  for(auto&kv:byDelta) cout<<"  Delta="<<kv.first<<" total="<<kv.second.first<<" sus="<<kv.second.second<<"\n";
}
