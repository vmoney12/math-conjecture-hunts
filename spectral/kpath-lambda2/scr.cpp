#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
const vector<double> AL={0,0.01,0.05,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.95,0.99,0.999,1.0};
struct Rec{double best; long ties; string g; bool mx; void up(double v,const string&s){ double sv=mx?v:-v; if(sv>best+1e-9){best=sv;ties=1;g=s;} else if(fabs(sv-best)<=1e-9) ties++; }};
int main(int argc,char**argv){ string fan=argv[1],ppow=argv[2],weak=argv[3];
  int Q=AL.size(); vector<Rec> R(2+2*Q); for(auto&r:R){r.best=-1e18;r.ties=0;r.mx=true;} R[1].mx=false;
  map<string,vector<double>> special; string line; long cnt=0;
  while(getline(cin,line)){ if(line.empty())continue; const char*s=line.c_str(); int n=s[0]-63; s++;
    Eigen::MatrixXd A=Eigen::MatrixXd::Zero(n,n); int kk=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int byte=s[kk/6]-63; int bit=(byte>>(5-kk%6))&1; A(i,j)=A(j,i)=bit; kk++;}
    cnt++; Eigen::VectorXd d=A.rowwise().sum(); Eigen::MatrixXd L=-A; for(int i=0;i<n;i++) L(i,i)=d[i];
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> eL(L,Eigen::EigenvaluesOnly); double a=eL.eigenvalues()[1];
    vector<double> vals={a,a}; R[0].up(a,line); R[1].up(a,line);
    for(int q=0;q<Q;q++){ Eigen::MatrixXd M=(1-AL[q])*A; for(int i=0;i<n;i++) M(i,i)=AL[q]*d[i];
      Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> e(M,Eigen::EigenvaluesOnly); double r1=e.eigenvalues()[n-1], r2=e.eigenvalues()[n-2];
      R[2+q].up(r1,line); R[2+Q+q].up(r2,line); vals.push_back(r1); vals.push_back(r2);}
    if(line==fan||line==ppow||line==weak) special[line]=vals; }
  auto chk=[&](int idx,const string&who,int vi){ auto it=special.find(who); if(it==special.end()) return string("MISSING");
    double v=it->second[vi]; double sv=R[idx].mx?v:-v; bool at=fabs(sv-R[idx].best)<=1e-9;
    char buf[200]; snprintf(buf,200,"%s%s gap=%.3g", at?"attains":"NOT", at&&R[idx].ties==1?",unique":(at?",TIED":""), R[idx].best-sv); return string(buf);};
  printf("graphs=%ld\n",cnt);
  printf(" max a: %.9f ties=%ld fan:%s\n",R[0].best,R[0].ties,chk(0,fan,0).c_str());
  printf(" min a: %.9f ties=%ld ppow:%s\n",-R[1].best,R[1].ties,chk(1,ppow,1).c_str());
  for(int q=0;q<Q;q++){ printf(" a=%.3f max rho: ties=%ld fan:%s | max lam2: ties=%ld weak:%s %s\n",AL[q],R[2+q].ties,chk(2+q,fan,2+2*q).c_str(),R[2+Q+q].ties,chk(2+Q+q,weak,3+2*q).c_str(), R[2+Q+q].g.c_str()); }
}
