// Minimum spectral radius over all signings (switching classes) of the circulant C_n(1,2).
// Spanning tree = path 0-1-...-(n-1), all +1. Non-tree edges: (n-1,0) and the n step-2 edges, each +-1,
// so 2^(n+1) signings, one per switching class.
// Prune with rho^4 >= max_i (A^4)_ii = max_i sum_j (A^2)_ij^2. Exact eigenvalues for the rest.
#include <bits/stdc++.h>
#include <Eigen/Dense>
#include <omp.h>
using namespace std; using namespace Eigen;
int main(int argc,char**argv){ int n=atoi(argv[1]); int topbits=argc>2?atoi(argv[2]):8;
 double rminus=2*sqrt(pow(cos(M_PI/n),2)+pow(cos(2*M_PI/n),2));
 int ne=n+1; vector<pair<int,int>> E; E.push_back({n-1,0}); for(int i=0;i<n;i++) E.push_back({i,(i+2)%n});
 long long total=1LL<<ne; if(topbits>ne) topbits=ne; long long chunks=1LL<<topbits, per=total>>topbits;
 double thr4=pow(rminus,4)+1e-9;
 double gmin=1e9; long long nmin=0, nev=0; long long below=0; string witness;
 #pragma omp parallel
 { double lmin=1e9; long long lnmin=0, lnev=0, lbelow=0; string lw;
   vector<vector<int>> A(n,vector<int>(n,0));
   #pragma omp for schedule(dynamic,1)
   for(long long c=0;c<chunks;c++){
     for(long long x=0;x<per;x++){ long long code=(c*per)|x;
       for(int i=0;i<n;i++) for(int j=0;j<n;j++) A[i][j]=0;
       for(int i=0;i+1<n;i++) A[i][i+1]=A[i+1][i]=1;
       for(int k=0;k<ne;k++){int s=((code>>k)&1)?-1:1; auto [u,v]=E[k]; A[u][v]=A[v][u]=s;}
       // prune
       double mx=0; bool skip=false;
       for(int i=0;i<n && !skip;i++){ double s=0; for(int j=0;j<n;j++){ int b=0; for(int t=0;t<n;t++) if(A[i][t]&&A[t][j]) b+=A[i][t]*A[t][j]; s+=b*b;} if(s>thr4) skip=true; }
       if(skip) continue;
       lnev++;
       MatrixXd M(n,n); for(int i=0;i<n;i++)for(int j=0;j<n;j++) M(i,j)=A[i][j];
       SelfAdjointEigenSolver<MatrixXd> es(M,EigenvaluesOnly); double r=max(es.eigenvalues()(n-1),-es.eigenvalues()(0));
       if(r<rminus-1e-9){ lbelow++; if(lw.empty()){ lw=to_string(code);} }
       if(r<lmin-1e-9){lmin=r; lnmin=1;} else if(fabs(r-lmin)<=1e-9) lnmin++;
     } }
   #pragma omp critical
   { nev+=lnev; below+=lbelow; if(!lw.empty()&&witness.empty()) witness=lw;
     if(lmin<gmin-1e-9){gmin=lmin;nmin=lnmin;} else if(fabs(lmin-gmin)<=1e-9) nmin+=lnmin; }
 }
 printf("n=%d signings=%lld eig_computed=%lld min_rho=%.12f rho_minus=%.12f diff=%.3e count_at_min=%lld below_rho_minus=%lld witness=%s\n",
   n,total,nev,gmin,rminus,gmin-rminus,nmin,below,witness.c_str());
}
