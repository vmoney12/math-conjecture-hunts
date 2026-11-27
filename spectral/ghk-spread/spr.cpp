// max adjacency spread lambda1 - lambdan over a graph6 stream; prints the max and up to 6 graphs within 1e-9
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(){
  string s; double best=-1; vector<string> ex; long cnt=0;
  while(getline(cin,s)){
    if(s.empty()) continue; int n=s[0]-63; Eigen::MatrixXd A=Eigen::MatrixXd::Zero(n,n); int k=0; const char*p=s.c_str()+1;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int byte=k/6,b=5-(k%6); if(((p[byte]-63)>>b)&1)A(i,j)=A(j,i)=1; k++;}
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(A,Eigen::EigenvaluesOnly);
    double sp=es.eigenvalues()(n-1)-es.eigenvalues()(0); cnt++;
    if(sp>best+1e-9){best=sp;ex.clear();}
    if(fabs(sp-best)<=1e-9&&ex.size()<6) ex.push_back(s);
  }
  printf("graphs=%ld maxspread=%.10f",cnt,best); for(auto&e:ex)printf(" %s",e.c_str()); printf("\n");
}
