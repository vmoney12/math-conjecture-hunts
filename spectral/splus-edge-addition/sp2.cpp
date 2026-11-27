// Guo (AIM 2021 report, Conj 0.2): s+(G+uv) >= s+(G) for every non-edge uv, s+ = sum of squares of positive adjacency eigenvalues.
// Reads graph6; prints the smallest s+(G+uv) - s+(G) seen, and every case below -1e-9.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
static double splus(const Eigen::MatrixXd&A){
  Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(A,Eigen::EigenvaluesOnly);
  double s=0; for(int i=0;i<A.rows();i++){double l=es.eigenvalues()(i); if(l>1e-12) s+=l*l;} return s;
}
int main(){
  string s; double best=1e18; string bg; int bu=-1,bv=-1; long cnt=0,viol=0;
  while(getline(cin,s)){
    if(s.empty()) continue;
    int n=s[0]-63; Eigen::MatrixXd A=Eigen::MatrixXd::Zero(n,n);
    int k=0; const char*p=s.c_str()+1;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int byte=k/6,b=5-(k%6); if(((p[byte]-63)>>b)&1)A(i,j)=A(j,i)=1; k++;}
    double s0=splus(A); cnt++;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++) if(A(i,j)==0){
      A(i,j)=A(j,i)=1; double d=splus(A)-s0; A(i,j)=A(j,i)=0;
      if(d<best){best=d;bg=s;bu=i;bv=j;}
      if(d<-1e-9){viol++; if(viol<=20) printf("VIOL %s u=%d v=%d diff=%.12f\n",s.c_str(),i,j,d);}
    }
  }
  printf("graphs=%ld violations=%ld min_diff=%.12f at %s u=%d v=%d\n",cnt,viol,best,bg.c_str(),bu,bv);
}
