// one pass: max of lambda1 - 2m/n (irregularity) and max principal ratio over connected graphs (graph6 input)
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std; using namespace Eigen;
int main(){ string line; double b1=-1,b2=-1; vector<string> a1,a2;
 while(getline(cin,line)){ if(line.empty())continue; int n=line[0]-63; MatrixXd A=MatrixXd::Zero(n,n); int k=0,m=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int b=1+k/6,bit=5-k%6; if(((line[b]-63)>>bit)&1){A(i,j)=A(j,i)=1;m++;} k++;}
  SelfAdjointEigenSolver<MatrixXd> es(A); double v1=es.eigenvalues()(n-1)-2.0*m/n; VectorXd x=es.eigenvectors().col(n-1).cwiseAbs(); double v2=x.maxCoeff()/x.minCoeff();
  if(v1>b1+1e-10){b1=v1;a1.clear();a1.push_back(line);} else if(fabs(v1-b1)<=1e-10) a1.push_back(line);
  if(v2>b2*(1+1e-9)){b2=v2;a2.clear();a2.push_back(line);} else if(fabs(v2-b2)<=1e-9*b2) a2.push_back(line);}
 printf("irr %.12f",b1); for(auto&s:a1) printf(" %s",s.c_str()); printf("\npr %.12f",b2); for(auto&s:a2) printf(" %s",s.c_str()); printf("\n"); }
