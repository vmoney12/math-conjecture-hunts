// Mohar median-eigenvalue conjecture: R(G) = max(|lambda_h|,|lambda_l|) <= sqrt(d-1), d = max degree.
// h = floor((n+1)/2), l = ceil((n+1)/2) (1-indexed, decreasing order). Reads graph6; reports per d the max of R - sqrt(d-1).
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(){ string line; Eigen::MatrixXd A; map<int,pair<double,string>> worst; map<int,long long> cnt; map<int,long long> viol;
 while(getline(cin,line)){ if(line.empty()) continue; const char*p=line.c_str(); int n=p[0]-63; p++;
  A.setZero(n,n); int bit=0,k=0,val=0; vector<int> deg(n,0);
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit==0){val=p[k++]-63;bit=6;} bit--; if((val>>bit)&1){A(i,j)=A(j,i)=1;deg[i]++;deg[j]++;} }
  int d=*max_element(deg.begin(),deg.end()); if(d<2) continue;
  Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(A,Eigen::EigenvaluesOnly); auto ev=es.eigenvalues(); // ascending
  int h=(n+1)/2, l=(n+2)/2; // 1-indexed in decreasing order
  double lh=ev(n-h), ll=ev(n-l); double R=max(fabs(lh),fabs(ll)); double m=R-sqrt(d-1.0);
  cnt[d]++; if(m>1e-9) viol[d]++;
  if(!worst.count(d)||m>worst[d].first) worst[d]={m,line};
 }
 for(auto&[d,w]:worst) printf("d=%d graphs=%lld violations=%lld max(R-sqrt(d-1))=%.10f e.g. %s\n",d,cnt[d],viol[d],w.first,w.second.c_str());
}
