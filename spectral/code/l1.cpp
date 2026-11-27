// Principal eigenvector l1 norm (l2-normalised) for core + ray of length R attached at v.
#include <Eigen/Dense>
#include <iostream>
#include <string>
#include <cstdio>
using namespace std; using namespace Eigen;
int main(int argc,char**argv){ int R=atoi(argv[1]); string s; double best=1e9; string bs; int bv=-1;
  while(getline(cin,s)){ if(s.empty())continue; int k=s[0]-63; int N=k+R;
    MatrixXd A0=MatrixXd::Zero(N,N); int bit=0;
    for(int j=1;j<k;j++)for(int i=0;i<j;i++){int c=s[1+bit/6]-63;int b=(c>>(5-bit%6))&1;bit++; if(b)A0(i,j)=A0(j,i)=1;}
    for(int r=0;r<R-1;r++){A0(k+r,k+r+1)=A0(k+r+1,k+r)=1;}
    for(int v=0;v<k;v++){ MatrixXd A=A0; A(v,k)=A(k,v)=1;
      SelfAdjointEigenSolver<MatrixXd> es(A); VectorXd x=es.eigenvectors().col(N-1).cwiseAbs();
      double l1=x.sum(); if(l1<best){best=l1;bs=s;bv=v;} }
  }
  printf("best l1 %.10f core %s v=%d\n",best,bs.c_str(),bv);
}
