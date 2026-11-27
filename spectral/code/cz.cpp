// Screen Cazenave 2611.03879 Sec.7 spectral conjectures on graph6 input.
// c2 = mu1-2-lam2 ; c5 = 2m - mu2 - rk(A) ; c6b = mu2^2-4lam2-1 ; c6c = mu1^2-4lam2-8
#include <Eigen/Dense>
#include <iostream>
#include <string>
#include <cstdio>
#include <cmath>
using namespace std; using namespace Eigen;
int main(){
  string s; double best[4]={1e9,1e9,1e9,1e9}; string bg[4]; long cnt=0, neg[4]={0,0,0,0};
  while(getline(cin,s)){
    if(s.empty())continue; int n=s[0]-63; MatrixXd A=MatrixXd::Zero(n,n);
    int bit=0; size_t p=1; int m=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int c=s[p+bit/6]-63; int b=(c>>(5-bit%6))&1; bit++; if(b){A(i,j)=A(j,i)=1;m++;}}
    MatrixXd L=-A; for(int i=0;i<n;i++)L(i,i)=A.row(i).sum();
    SelfAdjointEigenSolver<MatrixXd> ea(A,EigenvaluesOnly), el(L,EigenvaluesOnly);
    VectorXd a=ea.eigenvalues(), l=el.eigenvalues();
    double lam2=a(n-2), mu1=l(n-1), mu2=l(n-2); int rk=0; for(int i=0;i<n;i++) if(fabs(a(i))>1e-7) rk++;
    double c[4]={mu1-2-lam2, 2.0*m-mu2-rk, mu2*mu2-4*lam2-1, mu1*mu1-4*lam2-8};
    for(int k=0;k<4;k++){ if(c[k]<best[k]){best[k]=c[k];bg[k]=s;} if(c[k]<-1e-9) neg[k]++; }
    cnt++;
  }
  printf("count %ld\n",cnt);
  const char* nm[4]={"conj2 mu1-2-lam2","conj5 2m-mu2-rk","conj6ii mu2^2-4lam2-1","conj6iii mu1^2-4lam2-8"};
  for(int k=0;k<4;k++) printf("%s min %.10f at %s  negatives %ld\n",nm[k],best[k],bg[k].c_str(),neg[k]);
}
