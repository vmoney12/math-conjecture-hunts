// Read trees in graph6 (from gentreeg -> sparse6? use geng format via gentreeg default = sparse6)
// We parse gentreeg's default output (sparse6) is messy; call gentreeg with -g? not supported. Use pipe through nauty-copyg -g.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int n; vector<vector<int>> adj;
bool parse_g6(const string&s){ int p=0; n=s[p++]-63; adj.assign(n,{}); int k=0; int bit=6; int cur=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(bit==6){cur=s[p++]-63;bit=0;} int b=(cur>>(5-bit))&1; bit++; if(b){adj[i].push_back(j);adj[j].push_back(i);} } return true;}
int main(int argc,char**argv){
  string line; map<int,pair<double,string>> best; map<int,pair<double,string>> best2; // diameter -> (rho, g6)
  map<int,long> cnt;
  while(getline(cin,line)){ if(line.empty())continue; parse_g6(line);
    vector<vector<int>> d(n,vector<int>(n,-1));
    for(int s=0;s<n;s++){ queue<int>q; q.push(s); d[s][s]=0; while(!q.empty()){int u=q.front();q.pop(); for(int v:adj[u]) if(d[s][v]<0){d[s][v]=d[s][u]+1;q.push(v);}}}
    vector<int> e(n,0); int diam=0; for(int i=0;i<n;i++){for(int j=0;j<n;j++) e[i]=max(e[i],d[i][j]); diam=max(diam,e[i]);}
    Eigen::MatrixXd M=Eigen::MatrixXd::Zero(n,n);
    for(int i=0;i<n;i++)for(int j=0;j<n;j++) if(i!=j && d[i][j]==min(e[i],e[j])) M(i,j)=d[i][j];
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(M,Eigen::EigenvaluesOnly);
    double rho=es.eigenvalues()(n-1);
    cnt[diam]++;
    auto it=best.find(diam);
    if(it==best.end()||rho>it->second.first+1e-9){ if(it!=best.end()) best2[diam]=it->second; best[diam]={rho,line}; }
    else if(best2.find(diam)==best2.end()||rho>best2[diam].first+1e-9){ if(fabs(rho-it->second.first)>1e-9) best2[diam]={rho,line}; else best2[diam]={rho,line+" TIE"}; }
  }
  for(auto&kv:best){ printf("n=%d d=%d count=%ld rho=%.9f %s | second %.9f %s\n",n,kv.first,cnt[kv.first],kv.second.first,kv.second.second.c_str(), best2.count(kv.first)?best2[kv.first].first:0.0, best2.count(kv.first)?best2[kv.first].second.c_str():"-"); }
}
