// Hong 1993: among connected graphs with n vertices, e edges, does every minimiser of the spectral radius have Delta-delta<=1?
// For each e: best rho among graphs with Delta-delta<=1 ("ok") and among Delta-delta>=2 ("bad"), with all graphs within tol of each.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
struct Best{ double v=1e18; vector<string> g; };
int main(){ string line; map<int,pair<Best,Best>> M; long cnt=0; const double tol=1e-9;
  while(getline(cin,line)){ const char*s=line.c_str(); int n=s[0]-63; int bit=0,pos=1; Eigen::MatrixXd A=Eigen::MatrixXd::Zero(n,n); vector<int> d(n,0); int e=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int v=s[pos]-63;int b=(v>>(5-bit))&1;if(++bit==6){bit=0;pos++;} if(b){A(i,j)=A(j,i)=1;d[i]++;d[j]++;e++;}}
    int D=*max_element(d.begin(),d.end()), dl=*min_element(d.begin(),d.end());
    cnt++; { auto &P0=M[e]; Best &B0=(D-dl<=1)?P0.first:P0.second; double sq=0; for(int x:d) sq+=double(x)*x; if(sqrt(sq/n) > B0.v + 1e-6) continue; }
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(A,Eigen::EigenvaluesOnly); double r=es.eigenvalues()(n-1);
    auto &P=M[e]; Best &B = (D-dl<=1)?P.first:P.second;
    if(r<B.v-tol){B.v=r;B.g.clear();B.g.push_back(line);} else if(fabs(r-B.v)<=tol && B.g.size()<20) B.g.push_back(line); }
  printf("graphs %ld\n",cnt);
  for(auto&kv:M){ auto&ok=kv.second.first; auto&bad=kv.second.second;
    printf("e=%d ok=%.12f (%zu) bad=%.12f (%zu) gap=%.3e%s\n",kv.first,ok.v,ok.g.size(),bad.v,bad.g.size(),bad.v-ok.v,(bad.v<=ok.v+tol)?"  <<< VIOLATION":"");
    for(auto&g:ok.g) printf("  ok %s\n",g.c_str()); for(auto&g:bad.g) printf("  bad %s\n",g.c_str()); } }
