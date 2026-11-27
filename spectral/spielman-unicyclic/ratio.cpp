// max of lambda2/lambdan (Laplacian, ascending) over graph6 input; prints top K distinct values with graphs
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(int argc,char**argv){ int K=argc>1?atoi(argv[1]):5; string line; vector<pair<double,string>> top; long cnt=0;
  while(getline(cin,line)){ const char*s=line.c_str(); int n=s[0]-63; int bit=0,pos=1; Eigen::MatrixXd L=Eigen::MatrixXd::Zero(n,n);
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int v=s[pos]-63;int b=(v>>(5-bit))&1;if(++bit==6){bit=0;pos++;} if(b){L(i,j)=L(j,i)=-1;L(i,i)+=1;L(j,j)+=1;}}
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(L,Eigen::EigenvaluesOnly); auto ev=es.eigenvalues(); double r=ev(1)/ev(n-1); cnt++;
    top.push_back({r,line}); if((int)top.size()>4*K){ sort(top.begin(),top.end(),greater<>()); top.resize(K);} }
  sort(top.begin(),top.end(),greater<>()); if((int)top.size()>K) top.resize(K);
  printf("graphs %ld\n",cnt); for(auto&p:top) printf("%.12f %s\n",p.first,p.second.c_str()); }
