// pass graph6 lines with lambda_2 >= t - 1e-9
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(int argc,char**argv){
  double t=atof(argv[1]); string line; Eigen::MatrixXd A;
  ios::sync_with_stdio(false);
  while(getline(cin,line)){
    if(line.empty()) continue;
    const char*p=line.c_str(); int n=p[0]-63; p++;
    A.setZero(n,n); int bit=0,k=0,val=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit==0){val=p[k++]-63;bit=6;} bit--; if((val>>bit)&1){A(i,j)=A(j,i)=1;} }
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(A, Eigen::EigenvaluesOnly);
    if(es.eigenvalues()(n-2) >= t-1e-9) cout<<line<<'\n';
  }
}
