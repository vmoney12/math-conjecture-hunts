// Switching conjecture for main eigenvalues (Akbari-Franca-Ghasemian-Javarsineh-de Lima, LAA 2021):
// for connected G (not K2, K4-e) some s in {+-1}^n makes every distinct eigenvalue of S A S main,
// i.e. for every eigenspace E of A, the orthogonal projection of s onto E is nonzero.
// Input graph6. Tries s = all ones, then pseudo-random s, then all 2^(n-1) in order. Reports failures.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std; using namespace Eigen;
int main(int argc,char**argv){ double T=argc>1?atof(argv[1]):1e-8; string line; long long cnt=0,fails=0,maxtries=0; double mingap=1e9, minproj_ok=1e9; string mgg,mpg;
 long long hist[8]={0};
 mt19937_64 rng(12345);
 while(getline(cin,line)){ if(line.empty())continue; int n=line[0]-63; MatrixXd A=MatrixXd::Zero(n,n); int k=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int b=1+k/6,bit=5-k%6; if(((line[b]-63)>>bit)&1){A(i,j)=A(j,i)=1;} k++;}
  cnt++; SelfAdjointEigenSolver<MatrixXd> es(A); VectorXd ev=es.eigenvalues(); MatrixXd V=es.eigenvectors();
  vector<int> grp(n); int g=0; grp[0]=0;
  for(int i=1;i<n;i++){ double d=ev(i)-ev(i-1); if(d>1e-7){g++; if(d<mingap){mingap=d;mgg=line;}} grp[i]=g; }
  int G=g+1; long long tries=0; bool ok=false; double bestmin=0;
  auto test=[&](unsigned long long m)->double{ VectorXd s(n); for(int i=0;i<n;i++) s(i)=(i==0||!((m>>(i-1))&1))?1.0:-1.0;
    VectorXd p=V.transpose()*s; vector<double> q(G,0.0); for(int i=0;i<n;i++) q[grp[i]]+=p(i)*p(i);
    return *min_element(q.begin(),q.end()); };
  unsigned long long full=1ULL<<(n-1);
  double r=test(0); tries=1; if(r>T){ok=true;bestmin=r;}
  for(int t=0;t<64&&!ok;t++){ unsigned long long m=rng()%full; r=test(m); tries++; if(r>T){ok=true;bestmin=r;} }
  for(unsigned long long m=0;m<full&&!ok;m++){ r=test(m); tries++; if(r>T){ok=true;bestmin=r;} }
  if(!ok){fails++; printf("FAIL %s distinct=%d\n",line.c_str(),G); fflush(stdout);}
  else { if(bestmin<minproj_ok){minproj_ok=bestmin;mpg=line;} int h=0; long long tt=tries; while(tt>1&&h<7){tt>>=1;h++;} hist[h]++; }
  if(tries>maxtries) maxtries=tries; }
 printf("graphs=%lld fails=%lld maxtries=%lld min_group_gap=%.3e (%s) min_proj_of_found_s=%.3e (%s)\ntries histogram (log2 buckets):",cnt,fails,maxtries,mingap,mgg.c_str(),minproj_ok,mpg.c_str());
 for(int h=0;h<8;h++) printf(" %lld",hist[h]); printf("\n"); }
