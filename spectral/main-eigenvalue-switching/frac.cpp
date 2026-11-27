// fraction of switchings s (mod global sign) that make all distinct eigenvalues main; prints the 8 smallest
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std; using namespace Eigen;
int main(int argc,char**argv){ double T=argc>1?atof(argv[1]):1e-6; string line; vector<pair<double,string>> worst;
 while(getline(cin,line)){ if(line.empty())continue; int n=line[0]-63; MatrixXd A=MatrixXd::Zero(n,n); int k=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int b=1+k/6,bit=5-k%6; if(((line[b]-63)>>bit)&1){A(i,j)=A(j,i)=1;} k++;}
  SelfAdjointEigenSolver<MatrixXd> es(A); VectorXd ev=es.eigenvalues(); MatrixXd Vt=es.eigenvectors().transpose();
  vector<int> grp(n); int g=0; grp[0]=0; for(int i=1;i<n;i++){ if(ev(i)-ev(i-1)>1e-7) g++; grp[i]=g; } int G=g+1;
  unsigned long long full=1ULL<<(n-1), good=0; VectorXd s(n);
  for(unsigned long long m=0;m<full;m++){ for(int i=0;i<n;i++) s(i)=(i==0||!((m>>(i-1))&1))?1.0:-1.0;
    VectorXd p=Vt*s; vector<double> q(G,0.0); for(int i=0;i<n;i++) q[grp[i]]+=p(i)*p(i);
    if(*min_element(q.begin(),q.end())>T) good++; }
  worst.push_back({double(good)/full,line}); sort(worst.begin(),worst.end()); if(worst.size()>8) worst.pop_back(); }
 for(auto&w:worst) printf("%.6f %s\n",w.first,w.second.c_str()); }
