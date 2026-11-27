// For each core graph (graph6) and each vertex v, attach a path ray of length R at v.
// lamD = top adjacency eigenvalue, muD = top Laplacian eigenvalue of core+ray.
// score s = lamD - muD + 2 (conj2: lam2 <= mu1-2 ; two far copies give lam2->lamD, mu1->muD)
// also s6 = 4*lamD+8 - muD^2 (conj 6iii)
#include <Eigen/Dense>
#include <iostream>
#include <string>
#include <cstdio>
using namespace std; using namespace Eigen;
int R=80;
int main(int argc,char**argv){ if(argc>1)R=atoi(argv[1]);
  string s; double best=-1e9,best6=-1e9; string bs,bs6; int bv=-1,bv6=-1; double bl=0,bm=0,bl6=0,bm6=0;
  while(getline(cin,s)){ if(s.empty())continue; int k=s[0]-63; int N=k+R;
    MatrixXd A0=MatrixXd::Zero(N,N); int bit=0;
    for(int j=1;j<k;j++)for(int i=0;i<j;i++){int c=s[1+bit/6]-63;int b=(c>>(5-bit%6))&1;bit++; if(b)A0(i,j)=A0(j,i)=1;}
    for(int r=0;r<R-1;r++){A0(k+r,k+r+1)=A0(k+r+1,k+r)=1;}
    for(int v=0;v<k;v++){ MatrixXd A=A0; A(v,k)=A(k,v)=1;
      MatrixXd L=-A; for(int i=0;i<N;i++)L(i,i)=A.row(i).sum();
      SelfAdjointEigenSolver<MatrixXd> ea(A,EigenvaluesOnly), el(L,EigenvaluesOnly);
      double lam=ea.eigenvalues()(N-1), mu=el.eigenvalues()(N-1);
      double sc=lam-mu+2, s6=4*lam+8-mu*mu;
      if(lam>2.001){ if(sc>best){best=sc;bs=s;bv=v;bl=lam;bm=mu;} if(s6>best6){best6=s6;bs6=s;bv6=v;bl6=lam;bm6=mu;} }
    }
  }
  printf("conj2 best s=%.10f core %s v=%d lamD=%.8f muD=%.8f\n",best,bs.c_str(),bv,bl,bm);
  printf("conj6iii best s6=%.10f core %s v=%d lamD=%.8f muD=%.8f\n",best6,bs6.c_str(),bv6,bl6,bm6);
}
