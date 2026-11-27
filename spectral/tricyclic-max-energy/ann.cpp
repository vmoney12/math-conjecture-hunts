// Simulated annealing for maximal energy among connected graphs with n vertices and n-1+c edges (c = cyclomatic number).
// Compares with P_n^{6,6,6} (c=3): hexagons H1,H2 joined by an edge to one end of P_{n-18}, H3 to the other end.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std; using namespace Eigen;
int n,c; mt19937_64 rng;
double energy(const MatrixXd&A){ SelfAdjointEigenSolver<MatrixXd> es(A,EigenvaluesOnly); return es.eigenvalues().cwiseAbs().sum(); }
bool connected(const MatrixXd&A){ vector<int> seen(n,0); vector<int> st{0}; seen[0]=1; int cnt=1;
 while(!st.empty()){int u=st.back(); st.pop_back(); for(int v=0;v<n;v++) if(A(u,v)!=0&&!seen[v]){seen[v]=1;cnt++;st.push_back(v);} } return cnt==n; }
string g6(const MatrixXd&A){ string s; s+=char(n+63); int k=0,b=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){ b=(b<<1)|(A(i,j)!=0); k++; if(k==6){s+=char(b+63);k=0;b=0;} } if(k){ b<<=(6-k); s+=char(b+63);} return s; }
MatrixXd p666(){ MatrixXd A=MatrixXd::Zero(n,n); auto e=[&](int u,int v){A(u,v)=A(v,u)=1;};
 for(int h=0;h<3;h++) for(int i=0;i<6;i++) e(6*h+i,6*h+(i+1)%6);
 for(int p=18;p<n-1;p++) e(p,p+1); e(0,18); e(6,18); e(12,n-1); return A; }
int main(int argc,char**argv){ n=atoi(argv[1]); c=atoi(argv[2]); long steps=atol(argv[3]); int restarts=atoi(argv[4]); rng.seed(atoi(argv[5]));
 int m=n-1+c; double Eref=(c==3&&n>=19)?energy(p666()):0; double gbest=-1; string gbg;
 for(int r=0;r<restarts;r++){
  MatrixXd A; if(r==0&&c==3&&n>=19) A=p666(); else { // random spanning tree + c random edges
    A=MatrixXd::Zero(n,n); vector<int> perm(n); iota(perm.begin(),perm.end(),0); shuffle(perm.begin(),perm.end(),rng);
    for(int i=1;i<n;i++){int j=rng()%i; A(perm[i],perm[j])=A(perm[j],perm[i])=1;}
    int added=0; while(added<c){int u=rng()%n,v=rng()%n; if(u!=v&&A(u,v)==0){A(u,v)=A(v,u)=1;added++;}} }
  double E=energy(A), best=E; MatrixXd B=A;
  for(long t=0;t<steps;t++){ double T=0.5*(1.0-double(t)/steps)+1e-4;
   vector<pair<int,int>> ed; for(int j=1;j<n;j++)for(int i=0;i<j;i++) if(A(i,j)!=0) ed.push_back({i,j});
   auto [a,b]=ed[rng()%ed.size()]; int u,v; do{u=rng()%n;v=rng()%n;}while(u==v||A(u,v)!=0);
   A(a,b)=A(b,a)=0; A(u,v)=A(v,u)=1;
   if(!connected(A)){A(a,b)=A(b,a)=1;A(u,v)=A(v,u)=0;continue;}
   double E2=energy(A); if(E2>=E || exp((E2-E)/T)>uniform_real_distribution<double>(0,1)(rng)){E=E2; if(E>best+1e-12){best=E;B=A;}}
   else {A(a,b)=A(b,a)=1;A(u,v)=A(v,u)=0;} }
  fprintf(stderr,"  restart %d best %.10f %s\n",r,best,g6(B).c_str()); if(best>gbest){gbest=best;gbg=g6(B);} }
 printf("n=%d c=%d best=%.10f %s ref_P666=%.10f diff=%.3e\n",n,c,gbest,gbg.c_str(),Eref,gbest-Eref); }
