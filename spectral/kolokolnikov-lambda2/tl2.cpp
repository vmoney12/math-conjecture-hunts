// Kolokolnikov Conj 4.2: among trees with max degree <= d on n vertices, is the Bethe tree the unique maximiser of lambda2 (Laplacian)?
// Usage: nauty-gentreeg -q -D<d> n | nauty-copyg -gq | ./tl2 c_bethe
// Counts eigenvalues of L - cI below 0 by the Jacobs-Trevisan / Braga-Rodrigues-Trevisan tree diagonalization (O(n)).
#include <bits/stdc++.h>
using namespace std;
int n; vector<int> adj[64]; int ord[64], par[64];
int below(double c){ // number of Laplacian eigenvalues < c
  double a[64]; bool cut[64];
  for(int i=0;i<n;i++){a[i]=adj[i].size()-c; cut[i]=false;}
  for(int t=n-1;t>=1;t--){int v=ord[t]; int p=par[v];
    if(cut[v]) continue;
    if(fabs(a[v])<1e-13){ a[v]=2; a[p]=-0.5; cut[p]=true; /* p's edge to its parent removed */ }
    else a[p]-=1.0/a[v];
  }
  int neg=0; for(int i=0;i<n;i++) if(a[i]<0) neg++; return neg;
}
int main(int argc,char**argv){
  double cb=atof(argv[1]); double c1=cb-1e-9, c0=cb*0.9;
  string s; long tot=0, near=0, viol=0; vector<pair<double,string>> top;
  while(getline(cin,s)){ if(s.empty())continue; n=s[0]-63; for(int i=0;i<n;i++)adj[i].clear();
    int k=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){int c=s[1+k/6]-63; if((c>>(5-k%6))&1){adj[i].push_back(j);adj[j].push_back(i);} k++;}
    // BFS from 0
    int h=0,tl=0; ord[tl++]=0; par[0]=-1; vector<char> seen(n,0); seen[0]=1;
    while(h<tl){int u=ord[h++]; for(int w:adj[u]) if(!seen[w]){seen[w]=1;par[w]=u;ord[tl++]=w;}}
    tot++;
    if(below(c0)<=1){ near++;
      double lo=c0,hi=n; for(int it=0;it<60;it++){double m=(lo+hi)/2; if(below(m)<=1) lo=m; else hi=m;}
      top.push_back({lo,s}); sort(top.rbegin(),top.rend()); if(top.size()>8) top.pop_back();
      if(below(c1)<=1) { viol++; }
    }
  }
  printf("trees=%ld bethe_lambda2=%.12f near(>=0.9 bethe)=%ld at_or_above_bethe=%ld\n",tot,cb,near,viol);
  for(auto&[v,g]:top) printf("  %.12f %s\n",v,g.c_str());
}
