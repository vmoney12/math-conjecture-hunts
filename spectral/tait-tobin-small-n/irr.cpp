#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std; using namespace Eigen;
int main(){ string line; double best=-1; vector<string> arg; int N=0;
 while(getline(cin,line)){ if(line.empty())continue; int n=line[0]-63; N=n; MatrixXd A=MatrixXd::Zero(n,n); int k=0,m=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int b=1+k/6,bit=5-k%6; if(((line[b]-63)>>bit)&1){A(i,j)=A(j,i)=1;m++;} k++;}
  SelfAdjointEigenSolver<MatrixXd> es(A,EigenvaluesOnly); double v=es.eigenvalues()(n-1)-2.0*m/n;
  if(v>best+1e-10){best=v;arg.clear();arg.push_back(line);} else if(fabs(v-best)<=1e-10) arg.push_back(line);}
 printf("best %.12f",best); for(auto&s:arg) printf(" %s",s.c_str()); printf("\n"); }
