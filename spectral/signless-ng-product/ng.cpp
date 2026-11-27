#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(){ string s; double best=-1; string bs; long cnt=0; int N=0;
 while(getline(cin,s)){ if(s.empty())continue; int n=s[0]-63; N=n; vector<int> bits; for(size_t i=1;i<s.size();i++){int v=s[i]-63; for(int b=5;b>=0;b--) bits.push_back((v>>b)&1);} 
  Eigen::MatrixXd A=Eigen::MatrixXd::Zero(n,n); int k=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(bits[k++]) A(i,j)=A(j,i)=1; }
  Eigen::MatrixXd C=Eigen::MatrixXd::Ones(n,n)-Eigen::MatrixXd::Identity(n,n)-A;
  auto Q=[&](const Eigen::MatrixXd&M){ Eigen::MatrixXd D=Eigen::MatrixXd::Zero(n,n); for(int i=0;i<n;i++) D(i,i)=M.row(i).sum(); Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(D+M,Eigen::EigenvaluesOnly); return es.eigenvalues()(n-1);};
  double v=Q(A)*Q(C); cnt++; if(v>best+1e-9){best=v;bs=s;} }
 printf("n=%d graphs=%ld rho=%.9f rho/n^2=%.6f at %s\n",N,cnt,best,best/(N*(double)N),bs.c_str()); }
