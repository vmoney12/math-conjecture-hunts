// Minimum spectral radius over all 2^(n+1) signings (one per switching class) of C_n(1,2).
// Tree = path 0-1-...-(n-1) with sign +1; bit 0 = sign of edge (n-1,0), bit 1+i = sign of edge (i,i+2).
// Prune: Rayleigh quotient ||Ax||^2/||x||^2 <= rho^2 along a power iteration; if it exceeds
// rho_minus^2 + 1e-9 the signing cannot beat rho_minus. Otherwise exact eigenvalues (Eigen).
#include <bits/stdc++.h>
#include <Eigen/Dense>
#include <omp.h>
using namespace std; using namespace Eigen;
int main(int argc,char**argv){ int n=atoi(argv[1]); int topbits=argc>2?atoi(argv[2]):10; int maxit=argc>3?atoi(argv[3]):60;
 double rminus=2*sqrt(pow(cos(M_PI/n),2)+pow(cos(2*M_PI/n),2)); double thr2=rminus*rminus+1e-9;
 int ne=n+1; long long total=1LL<<ne; if(topbits>ne) topbits=ne; long long chunks=1LL<<topbits, per=total>>topbits;
 double gmin=1e9; long long nmin=0,nev=0,below=0; long long wcode=-1;
 #pragma omp parallel
 { double lmin=1e9; long long lnmin=0,lnev=0,lbelow=0,lw=-1; vector<double> s1(n),s2(n),x(n),y(n),x0(n);
   mt19937_64 rng(12345+omp_get_thread_num()); normal_distribution<double> nd; for(auto&v:x0) v=nd(rng);
   #pragma omp for schedule(dynamic,1)
   for(long long c=0;c<chunks;c++) for(long long xx=0;xx<per;xx++){ long long code=(c*per)|xx;
     for(int i=0;i<n;i++){ s1[i]=1; s2[i]=((code>>(1+i))&1)?-1:1; } s1[n-1]=(code&1)?-1:1;
     auto mul=[&](const vector<double>&a,vector<double>&b){ for(int i=0;i<n;i++){ int ip1=(i+1)%n, im1=(i+n-1)%n, ip2=(i+2)%n, im2=(i+n-2)%n;
         b[i]=s1[i]*a[ip1]+s1[im1]*a[im1]+s2[i]*a[ip2]+s2[im2]*a[im2]; } };
     x=x0; double nx=0; for(double v:x) nx+=v*v; bool pruned=false;
     for(int it=0;it<maxit;it++){ mul(x,y); double ny=0; for(double v:y) ny+=v*v; if(ny/nx>thr2){pruned=true;break;} double inv=1/sqrt(ny); for(int i=0;i<n;i++) x[i]=y[i]*inv; nx=1; }
     if(pruned) continue;
     lnev++; MatrixXd M=MatrixXd::Zero(n,n);
     for(int i=0;i<n;i++){ int ip1=(i+1)%n, ip2=(i+2)%n; M(i,ip1)=M(ip1,i)=s1[i]; M(i,ip2)=M(ip2,i)=s2[i]; }
     SelfAdjointEigenSolver<MatrixXd> es(M,EigenvaluesOnly); double r=max(es.eigenvalues()(n-1),-es.eigenvalues()(0));
     if(r<rminus-1e-9){lbelow++; if(lw<0) lw=code;}
     if(r<lmin-1e-9){lmin=r;lnmin=1;} else if(fabs(r-lmin)<=1e-9) lnmin++; }
   #pragma omp critical
   { nev+=lnev; below+=lbelow; if(lw>=0&&wcode<0) wcode=lw; if(lmin<gmin-1e-9){gmin=lmin;nmin=lnmin;} else if(fabs(lmin-gmin)<=1e-9) nmin+=lnmin; } }
 printf("n=%d signings=%lld eig_computed=%lld min_rho_among_unpruned=%.12f rho_minus=%.12f diff=%.3e count_at_min=%lld below_rho_minus=%lld witness_code=%lld\n",
   n,total,nev,gmin,rminus,gmin-rminus,nmin,below,wcode); fflush(stdout);
}
