// Cazenave (arXiv 2611.03879) spectral-only conjectures on connected graphs read as graph6:
// C2: lambda2 <= mu1 - 2 ; C5: mu2 + rk(A) <= 2m ; C6ii: mu2^2 >= 4 lambda2 + 1 ; C6iii: mu1^2 >= 4 lambda2 + 8 ;
// C1s: 2m >= lambda1^2 + (lambda2+1)^2  (strengthening of Conj 1). Prints violations and per-conjecture min slack.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(){ string s; long cnt=0; const int K=5; double mn[K]; string arg[K]; const char* nm[K]={"C2","C5","C6ii","C6iii","C1s"};
  for(int i=0;i<K;i++){mn[i]=1e18;}
  while(getline(cin,s)){ if(s.empty())continue; int n=s[0]-63; if(n<2) continue; Eigen::MatrixXd A=Eigen::MatrixXd::Zero(n,n); int idx=0,m=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if((s[1+idx/6]-63)>>(5-idx%6)&1){A(i,j)=A(j,i)=1;m++;} idx++; }
    Eigen::MatrixXd L=-A; for(int i=0;i<n;i++) L(i,i)=A.row(i).sum();
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> ea(A,Eigen::EigenvaluesOnly), el(L,Eigen::EigenvaluesOnly);
    auto a=ea.eigenvalues(); auto l=el.eigenvalues(); double l1=a[n-1], l2=a[n-2], mu1=l[n-1], mu2=l[n-2]; int rk=0; for(int i=0;i<n;i++) if(fabs(a[i])>1e-6) rk++;
    double sl[K]={mu1-2-l2, 2.0*m-mu2-rk, mu2*mu2-4*l2-1, mu1*mu1-4*l2-8, 2.0*m-l1*l1-(l2+1)*(l2+1)};
    cnt++;
    for(int i=0;i<K;i++){ if(sl[i]<mn[i]){mn[i]=sl[i];arg[i]=s;} if(sl[i]<-1e-9) printf("VIOL %s %s slack=%.12f\n",nm[i],s.c_str(),sl[i]); }
  }
  for(int i=0;i<K;i++) printf("min %s %.12f at %s\n",nm[i],mn[i],arg[i].c_str()); fprintf(stderr,"graphs=%ld\n",cnt);
}
