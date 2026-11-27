// Annealing for Mohar's median conjecture: maximize R(G) - sqrt(Delta-1), R = max(|lambda_h|,|lambda_l|),
// h = floor((n+1)/2), l = ceil((n+1)/2) in decreasing order. Graphs with max degree <= D on n vertices.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std; mt19937_64 rng;
int n,D; vector<vector<char>> A; vector<int> deg;
double score(double*Rout=nullptr,int*dout=nullptr){ int d=*max_element(deg.begin(),deg.end()); if(d<2) return -1e9;
  Eigen::MatrixXd M(n,n); for(int i=0;i<n;i++)for(int j=0;j<n;j++)M(i,j)=A[i][j];
  Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(M,Eigen::EigenvaluesOnly); auto ev=es.eigenvalues();
  int h=(n+1)/2,l=(n+2)/2; double R=max(fabs(ev(n-h)),fabs(ev(n-l))); if(Rout)*Rout=R; if(dout)*dout=d; return R-sqrt(D-1.0); }
string g6(){ string s; s+=char(n+63); int bit=0,val=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){ val=(val<<1)|A[i][j]; if(++bit==6){s+=char(val+63);bit=val=0;} } if(bit){val<<=(6-bit); s+=char(val+63);} return s; }
int main(int argc,char**argv){ n=atoi(argv[1]); D=atoi(argv[2]); long steps=atol(argv[3]); int R=atoi(argv[4]); rng.seed(atoi(argv[5])); double T0=argc>6?atof(argv[6]):0.2;
 double gbest=-1e9; string gb;
 for(int r=0;r<R;r++){ A.assign(n,vector<char>(n,0)); deg.assign(n,0);
  for(int k=0;k<n*D;k++){ int a=rng()%n,b=rng()%n; if(a!=b&&!A[a][b]&&deg[a]<D&&deg[b]<D){A[a][b]=A[b][a]=1;deg[a]++;deg[b]++;} }
  double cur=score(), best=cur; string bg=g6();
  for(long t=0;t<steps;t++){ double temp=T0*(1.0-double(t)/steps)+1e-4; int a=rng()%n,b=rng()%n; if(a==b) continue;
    bool add=!A[a][b]; if(add&&(deg[a]>=D||deg[b]>=D)){ // swap: remove a random edge at a full endpoint
      continue; }
    A[a][b]=A[b][a]=add; deg[a]+=add?1:-1; deg[b]+=add?1:-1; double x=score();
    if(x>=cur || exp((x-cur)/temp)>uniform_real_distribution<double>(0,1)(rng)){ cur=x; if(cur>best+1e-12){best=cur;bg=g6();} }
    else { A[a][b]=A[b][a]=!add; deg[a]+=add?-1:1; deg[b]+=add?-1:1; } }
  fprintf(stderr,"  n=%d D=%d r=%d best=%.10f %s\n",n,D,r,best,bg.c_str()); if(best>gbest){gbest=best;gb=bg;} }
 printf("n=%d D=%d best=%.10f %s\n",n,D,gbest,gb.c_str()); fflush(stdout); }
