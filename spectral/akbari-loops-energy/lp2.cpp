// For each graph: gain = max_S E(G_S) - E(G). Early exit once gain > T (argv[1]); graphs with gain <= T are fully
// enumerated and printed with their exact max gain and an optimal S.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std; using namespace Eigen;
int main(int argc,char**argv){ double T=atof(argv[1]); string line; long long cnt=0,low=0; double worst=1e9; string wg;
 while(getline(cin,line)){ if(line.empty())continue; int n=line[0]-63; MatrixXd A=MatrixXd::Zero(n,n); int k=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int b=1+k/6,bit=5-k%6; if(((line[b]-63)>>bit)&1){A(i,j)=A(j,i)=1;} k++;}
  cnt++; SelfAdjointEigenSolver<MatrixXd> es0(A,EigenvaluesOnly); double E0=es0.eigenvalues().cwiseAbs().sum();
  double best=-1e9; int bs=0;
  for(int S=1;S<(1<<n);S++){ MatrixXd B=A; int s=0; for(int i=0;i<n;i++) if(S>>i&1){B(i,i)=1;s++;}
    SelfAdjointEigenSolver<MatrixXd> es(B,EigenvaluesOnly); double E=(es.eigenvalues().array()-double(s)/n).abs().sum();
    if(E-E0>best){best=E-E0;bs=S;} if(best>T) break; }
  if(best<=T){low++; printf("LOW %s gain=%.10f S=%d E0=%.10f\n",line.c_str(),best,bs,E0);}
  if(best<worst){worst=best;wg=line;} }
 printf("graphs=%lld low(<=T)=%lld min_gain=%.10f at %s\n",cnt,low,worst,wg.c_str()); }
