// read graph6 from stdin; for each edge count m record min energy and up to 3 examples (with ties within 1e-9)
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(){
  string s; map<int, pair<double, vector<string>>> best;
  while(getline(cin,s)){
    if(s.empty()) continue;
    int n=s[0]-63; Eigen::MatrixXd A=Eigen::MatrixXd::Zero(n,n);
    int k=0,m=0; const char*p=s.c_str()+1; int bit=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){
      int byte=k/6, b=5-(k%6); int v=((p[byte]-63)>>b)&1; k++;
      if(v){A(i,j)=A(j,i)=1;m++;}
    }
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(A,Eigen::EigenvaluesOnly);
    double E=es.eigenvalues().cwiseAbs().sum();
    auto it=best.find(m);
    if(it==best.end()||E<it->second.first-1e-9){best[m]={E,{s}};}
    else if(fabs(E-it->second.first)<=1e-9 && it->second.second.size()<6) it->second.second.push_back(s);
  }
  for(auto&[m,pr]:best){ printf("m=%d minE=%.10f",m,pr.first); for(auto&g:pr.second) printf(" %s",g.c_str()); printf("\n");}
}
