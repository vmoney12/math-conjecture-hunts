// Max adjacency spectral radius among connected non-bipartite B_{r+1}-free graphs (book number <= r) read as graph6.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(int argc,char**argv){ int R=4; double best[5]; string bg[5]; for(int r=0;r<=R;r++){best[r]=0;bg[r]="";}
  vector<double> top[5]; string s; long cnt=0;
  while(getline(cin,s)){ if(s.empty())continue; int n=s[0]-63; vector<uint32_t> adj(n,0); int idx=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if((s[1+idx/6]-63)>>(5-idx%6)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;} idx++; }
    // bipartite?
    vector<int> col(n,-1); bool bip=true; col[0]=0; vector<int> st{0}; while(!st.empty()&&bip){int v=st.back();st.pop_back(); for(int u=0;u<n;u++) if(adj[v]>>u&1){ if(col[u]<0){col[u]=1-col[v];st.push_back(u);} else if(col[u]==col[v]){bip=false;break;} } }
    if(bip) continue; cnt++;
    int bk=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(adj[i]>>j&1) bk=max(bk,__builtin_popcount(adj[i]&adj[j]));
    if(bk>R) continue;
    Eigen::MatrixXd A=Eigen::MatrixXd::Zero(n,n); for(int i=0;i<n;i++) for(int j=0;j<n;j++) if(adj[i]>>j&1) A(i,j)=1;
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(A,Eigen::EigenvaluesOnly); double rho=es.eigenvalues()[n-1];
    for(int r=bk;r<=R;r++){ if(rho>best[r]+1e-9){best[r]=rho;bg[r]=s;} else if(fabs(rho-best[r])<=1e-9 && bg[r].find(s)==string::npos && bg[r].size()<400) bg[r]+=" "+s; }
  }
  for(int r=1;r<=R;r++) printf("r=%d max rho %.9f graphs: %s\n",r,best[r],bg[r].c_str()); fprintf(stderr,"nonbipartite=%ld\n",cnt);
}
