// Power sums S_a = sum mu_i^a (Laplacian) and S_a^+ = sum q_i^a (signless Laplacian), connected graphs.
// For each alpha in a grid, record min and max of (S^+ - S)/ (some scale) separately for bipartite and non-bipartite.
#include <Eigen/Dense>
#include <cstdio>
#include <string>
#include <iostream>
#include <cmath>
#include <vector>
using namespace std; typedef unsigned long long u64;
int n; u64 adj[64];
void parse(const string& s){ n=s[0]-63; for(int i=0;i<n;i++)adj[i]=0; int bit=0; size_t p=1;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int c=s[p+bit/6]-63; int b=(c>>(5-bit%6))&1; if(b){adj[i]|=1ULL<<j;adj[j]|=1ULL<<i;} bit++; } }
bool bip(){ int col[64]; for(int i=0;i<n;i++)col[i]=-1; for(int s=0;s<n;s++){ if(col[s]>=0)continue; col[s]=0; int st[64],sp=0; st[sp++]=s; while(sp){int v=st[--sp]; for(int u=0;u<n;u++) if(adj[v]>>u&1){ if(col[u]<0){col[u]=1-col[v]; st[sp++]=u;} else if(col[u]==col[v]) return false; } } } return true; }
int main(int argc,char**argv){ vector<double> al; for(double a=4.01;a<5.0;a+=0.01) al.push_back(a); for(double a=6.01;a<7.0;a+=0.01) al.push_back(a); for(double a=8.01;a<9.0;a+=0.02) al.push_back(a);
  int A=al.size(); vector<double> mn(A,1e18), mx(A,-1e18); vector<string> mnl(A), mxl(A); long long cnt=0, nb=0;
  string line; Eigen::MatrixXd L, Q; Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es;
  while(getline(cin,line)){ if(line.empty())continue; parse(line); if(cnt==0){L.resize(n,n);Q.resize(n,n);} cnt++;
    if(bip()) continue; nb++;
    for(int i=0;i<n;i++){ int d=__builtin_popcountll(adj[i]); for(int j=0;j<n;j++){ double a=(adj[i]>>j&1)?1.0:0.0; L(i,j)=(i==j?d:-a); Q(i,j)=(i==j?d:a);} }
    es.compute(L,Eigen::EigenvaluesOnly); Eigen::VectorXd mu=es.eigenvalues(); es.compute(Q,Eigen::EigenvaluesOnly); Eigen::VectorXd q=es.eigenvalues();
    for(int k=0;k<A;k++){ double s=0,sp=0; for(int i=0;i<n;i++){ if(mu[i]>1e-12) s+=pow(mu[i],al[k]); if(q[i]>1e-12) sp+=pow(q[i],al[k]); }
      double diff=sp-s; if(diff<mn[k]){mn[k]=diff; mnl[k]=line;} if(diff>mx[k]){mx[k]=diff; mxl[k]=line;} } }
  printf("n=%d connected=%lld nonbipartite=%lld\n",n,cnt,nb);
  for(int k=0;k<A;k++) printf("a=%.2f min(S+ - S)=% .6e [%s]  max=% .6e\n",al[k],mn[k],mnl[k].c_str(),mx[k]);
}
