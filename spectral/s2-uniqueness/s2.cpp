#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(){ string s; int n=-1; double best=-1e18; vector<string> arg; long cnt=0;
  while(getline(cin,s)){ if(s.empty())continue; n=s[0]-63; Eigen::MatrixXd Q=Eigen::MatrixXd::Zero(n,n);
    int k=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){int c=s[1+k/6]-63; if(c>>(5-k%6)&1){Q(i,j)=Q(j,i)=1;Q(i,i)+=1;Q(j,j)+=1;} k++;}
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(Q,Eigen::EigenvaluesOnly); auto ev=es.eigenvalues(); double v=ev(n-1)+ev(n-2); cnt++;
    if(v>best+1e-9){best=v;arg.clear();arg.push_back(s);} else if(v>best-1e-9 && arg.size()<10) arg.push_back(s);}
  printf("count %ld max S2=%.9f ties=%zu :",cnt,best,arg.size()); for(auto&g:arg)printf(" %s",g.c_str()); printf("\n");}
