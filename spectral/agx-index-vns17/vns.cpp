// Fast pass (no chi, no gamma unless needed): lambda1, D, r, alpha, avg degree
#include "inv.h"
int main(int argc,char**argv){ char buf[256]; int n=0; double best1=-1e9,best3=-1e9,best4=-1e9,min7=1e9,max2=-1e9; string g1,g3,g4,g7,g2; long cnt=0;
 while(fgets(buf,256,stdin)){ buf[strcspn(buf,"\n")]=0; parse_g6(buf); n=n_;
  // light compute: distances, alpha, lambda1
  int N=n_; unsigned full=(1u<<N)-1; int diam=0,rad=99; int m=0; for(int i=0;i<N;i++) m+=__builtin_popcount(adjm[i]); 
  for(int s=0;s<N;s++){ unsigned fr=1u<<s,seen=fr; int k=0; while(fr){ unsigned nf=0; for(unsigned Q=fr;Q;Q&=Q-1) nf|=adjm[__builtin_ctz(Q)]; nf&=~seen; if(!nf)break; k++; seen|=nf; fr=nf;} diam=max(diam,k); rad=min(rad,k);}
  function<int(unsigned)> mis=[&](unsigned P)->int{ if(!P) return 0; int best=-1,bd=-1; for(unsigned Q=P;Q;Q&=Q-1){int u=__builtin_ctz(Q); int d=__builtin_popcount(adjm[u]&P); if(d>bd){bd=d;best=u;}} if(bd<=0) return __builtin_popcount(P); return max(mis(P&~(1u<<best)), 1+mis(P&~(1u<<best)&~adjm[best]));};
  int alpha=mis(full);
  Eigen::MatrixXd A=Eigen::MatrixXd::Zero(N,N); for(int i=0;i<N;i++) for(int j=0;j<N;j++) if(adjm[i]>>j&1) A(i,j)=1;
  Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(A,Eigen::EigenvaluesOnly); double l1=es.eigenvalues()(N-1);
  double v1=l1-(double)m/N, v2=l1+diam, v3=l1*diam, v4=l1*rad, v7=l1-alpha; cnt++;
  if(v1>best1+1e-9){best1=v1;g1=buf;} if(v2>max2+1e-9){max2=v2;g2=buf;} if(v3>best3+1e-9){best3=v3;g3=buf;} if(v4>best4+1e-9){best4=v4;g4=buf;} if(v7<min7-1e-9){min7=v7;g7=buf;}
 }
 printf("n=%d graphs=%ld\n max(l1-dbar)=%.9f %s\n max(l1+D)=%.9f %s bound=%.9f\n max(l1*D)=%.9f %s\n max(l1*r)=%.9f %s\n min(l1-alpha)=%.9f %s bound=%.9f\n",n,cnt,best1,g1.c_str(),max2,g2.c_str(),n-1+2*cos(M_PI/(n+1)),best3,g3.c_str(),best4,g4.c_str(),min7,g7.c_str(),sqrt(n-1.0)-n+1);
}
