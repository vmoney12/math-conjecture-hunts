// Xi-Wang Conj 3.7: over strongly connected digraphs (digraph6 on stdin), for each alpha in a grid of (1/2,1),
// record the 6 smallest A_alpha spectral radii (with ties counted) and the digraph6 of each.
#include <Eigen/Dense>
#include <bits/stdc++.h>
using namespace std;
int n; 
bool parse(const string&s, vector<vector<int>>&A){
  if(s[0]!='&') return false; n=s[1]-63; A.assign(n,vector<int>(n,0)); int k=0;
  for(size_t i=2;i<s.size();i++){int v=s[i]-63; for(int b=5;b>=0;b--){ if(k<n*n){A[k/n][k%n]=(v>>b)&1;} k++;}}
  return true;}
bool strong(const vector<vector<int>>&A){
  for(int dir=0;dir<2;dir++){ vector<int> seen(n,0); vector<int> st={0}; seen[0]=1;
    while(!st.empty()){int u=st.back(); st.pop_back(); for(int v=0;v<n;v++){int a= dir?A[v][u]:A[u][v]; if(a&&!seen[v]){seen[v]=1; st.push_back(v);}}}
    for(int v=0;v<n;v++) if(!seen[v]) return false;} return true;}
int main(){
  vector<double> al; for(int i=0;i<50;i++) al.push_back(0.5+0.01*i); al.push_back(0.995); al.push_back(0.999);
  int K=al.size(); vector<vector<pair<double,string>>> best(K);
  string line; long long cnt=0, strongc=0; vector<vector<int>> A;
  while(getline(cin,line)){ cnt++; parse(line,A); if(!strong(A)) continue; strongc++;
    vector<int> d(n,0); for(int i=0;i<n;i++) for(int j=0;j<n;j++) d[i]+=A[i][j];
    for(int k=0;k<K;k++){ Eigen::MatrixXd M(n,n); for(int i=0;i<n;i++) for(int j=0;j<n;j++) M(i,j)=(1-al[k])*A[i][j]+(i==j?al[k]*d[i]:0);
      Eigen::EigenSolver<Eigen::MatrixXd> es(M,false); double r=-1e9; for(int i=0;i<n;i++) r=max(r,es.eigenvalues()[i].real());
      auto &B=best[k]; if(B.size()<8 || r<B.back().first){ B.push_back({r,line}); sort(B.begin(),B.end()); if(B.size()>8) B.pop_back(); } } }
  printf("digraphs=%lld strong=%lld\n",cnt,strongc);
  for(int k=0;k<K;k++){ printf("alpha=%.3f",al[k]); for(auto&p:best[k]) printf(" %.12f:%s",p.first,p.second.c_str()); printf("\n"); }
}
