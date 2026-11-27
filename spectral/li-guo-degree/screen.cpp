// Li-Guo (Filomat 2025): Conj 1.1 (L), Conj 2.22 (Q): sum_{x_i>=2}(x_i-2)^2 <= (1-1/d1) sum d_i(d_i-1); Conj 1.2: S_k(L) <= 2k + sqrt(k(1-1/d1) sum d_i(d_i-1))
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(int argc,char**argv){ string line; long cnt=0,v11=0,v12=0,v222=0,v12nonC=0; double m11=1e9,m222=1e9,m12=1e9; string b11,b222,b12;
  FILE*f11=fopen("v11.g6","w"),*f12=fopen("v12.g6","w"),*f222=fopen("v222.g6","w");
  while(getline(cin,line)){ if(line.empty())continue; const char*s=line.c_str(); int n=s[0]-63; s++;
    Eigen::MatrixXd A=Eigen::MatrixXd::Zero(n,n); int k=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int byte=s[k/6]-63; int bit=(byte>>(5-k%6))&1; A(i,j)=A(j,i)=bit; k++;}
    vector<double> d(n); double d1=0,R=0; for(int i=0;i<n;i++){d[i]=A.row(i).sum(); d1=max(d1,d[i]); R+=d[i]*(d[i]-1);}
    if(d1<1) continue; cnt++; R*= (1-1/d1);
    Eigen::MatrixXd D=Eigen::MatrixXd::Zero(n,n); for(int i=0;i<n;i++) D(i,i)=d[i];
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> eL(D-A,Eigen::EigenvaluesOnly), eQ(D+A,Eigen::EigenvaluesOnly);
    auto lv=eL.eigenvalues(), qv=eQ.eigenvalues(); double l1=0,l2=0;
    for(int i=0;i<n;i++){ if(lv[i]>=2-1e-12) l1+=(lv[i]-2)*(lv[i]-2); if(qv[i]>=2-1e-12) l2+=(qv[i]-2)*(qv[i]-2);}
    double g11=R-l1, g222=R-l2; if(g11<m11){m11=g11;b11=line;} if(g222<m222){m222=g222;b222=line;}
    if(g11<-1e-9){v11++; fprintf(f11,"%s\n",line.c_str());} if(g222<-1e-9){v222++; fprintf(f222,"%s\n",line.c_str());}
    double Sk=0, g12=1e9; for(int kk=1;kk<=n;kk++){ Sk+=lv[n-kk]; g12=min(g12, 2*kk+sqrt(kk*R)-Sk);} 
    if(g12<m12){m12=g12;b12=line;} if(g12<-1e-9){v12++; fprintf(f12,"%s\n",line.c_str());}
  }
  printf("graphs(with an edge)=%ld | C1.1 viol=%ld min=%.6f %s | C1.2 viol=%ld min=%.6f %s | C2.22 viol=%ld min=%.6f %s\n",cnt,v11,m11,b11.c_str(),v12,m12,b12.c_str(),v222,m222,b222.c_str());
}
