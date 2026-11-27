// max principal ratio x_max/x_min of the Perron vector over connected graphs (graph6 input)
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std; using namespace Eigen;
int main(){ string line; double best=-1; vector<string> arg;
 while(getline(cin,line)){ if(line.empty())continue; int n=line[0]-63; MatrixXd A=MatrixXd::Zero(n,n); int k=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int b=1+k/6,bit=5-k%6; if(((line[b]-63)>>bit)&1){A(i,j)=A(j,i)=1;} k++;}
  SelfAdjointEigenSolver<MatrixXd> es(A); VectorXd x=es.eigenvectors().col(n-1).cwiseAbs(); double v=x.maxCoeff()/x.minCoeff();
  if(v>best*(1+1e-10)){best=v;arg.clear();arg.push_back(line);} else if(fabs(v-best)<=1e-10*best) arg.push_back(line);}
 printf("best %.12f",best); for(auto&s:arg) printf(" %s",s.c_str()); printf("\n"); }
