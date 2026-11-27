// Akbari et al. Conj 1: for every simple graph G there is S with E(G_S) > E(G),
// E(G_S) = sum |lambda_i(A + J_S) - |S|/n|. Report graphs where no S gives a strict increase (tol 1e-9),
// and the minimum over graphs of max_S (E(G_S) - E(G)).
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std; using namespace Eigen;
int main(){ string line; double worst=1e9; string wg; long long cnt=0, fails=0;
 while(getline(cin,line)){ if(line.empty())continue; int n=line[0]-63; MatrixXd A=MatrixXd::Zero(n,n); int k=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int b=1+k/6,bit=5-k%6; if(((line[b]-63)>>bit)&1){A(i,j)=A(j,i)=1;} k++;}
  cnt++; SelfAdjointEigenSolver<MatrixXd> es0(A,EigenvaluesOnly); double E0=es0.eigenvalues().cwiseAbs().sum();
  double best=-1e9;
  for(int S=1;S<(1<<n);S++){ MatrixXd B=A; int s=0; for(int i=0;i<n;i++) if(S>>i&1){B(i,i)=1;s++;}
    SelfAdjointEigenSolver<MatrixXd> es(B,EigenvaluesOnly); double E=(es.eigenvalues().array()-double(s)/n).abs().sum();
    if(E-E0>best) best=E-E0; if(best>1e-6) break; }
  if(best<=1e-9){fails++; printf("NOSTRICT %s best=%.3e\n",line.c_str(),best);}
  if(best<worst){worst=best;wg=line;} }
 printf("graphs=%lld fails=%lld min_over_graphs_of_best=%.3e at %s (early exit above 1e-6)\n",cnt,fails,worst,wg.c_str()); }
