// Local search for Chen-Guo-Li-Wang Conj 20 with 2<=k<n/2: maximise mu_k(G)(n-mu_{n-k}(G))/(n(n-k)).
#include <Eigen/Dense>
#include <cstdio>
#include <random>
#include <vector>
#include <string>
#include <cmath>
using namespace std;
int n,k; vector<vector<int>> A;
Eigen::MatrixXd L; Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es;
double f(){ L.setZero(); for(int i=0;i<n;i++){int d=0; for(int j=0;j<n;j++) if(A[i][j]){L(i,j)=-1;d++;} L(i,i)=d;}
  es.compute(L,Eigen::EigenvaluesOnly); const auto& ev=es.eigenvalues(); return ev[n-k]*(n-ev[k])/((double)n*(n-k)); }
string g6(){ string s; s+=char(n+63); int bit=0,c=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){ c=(c<<1)|A[i][j]; bit++; if(bit==6){s+=char(c+63);bit=0;c=0;} } if(bit){ c<<=(6-bit); s+=char(c+63);} return s;}
bool shape(const vector<vector<int>>& B){ vector<int> uni; for(int v=0;v<n;v++){int d=0; for(int j=0;j<n;j++) d+=B[v][j]; if(d==n-1) uni.push_back(v);} if((int)uni.size()!=k) return false;
  vector<int> isS(n,0); for(int v:uni) isS[v]=1; vector<int> seen(n,0); int comp=0; for(int s=0;s<n;s++) if(!isS[s]&&!seen[s]){ comp++; vector<int> st{s}; seen[s]=1; while(!st.empty()){int v=st.back(); st.pop_back(); for(int u=0;u<n;u++) if(B[v][u]&&!isS[u]&&!seen[u]){seen[u]=1; st.push_back(u);} } } return comp>=k+1; }
bool charok(){ vector<vector<int>> B(n,vector<int>(n,0)); for(int i=0;i<n;i++)for(int j=0;j<n;j++) if(i!=j) B[i][j]=1-A[i][j]; return shape(A)||shape(B); }
int main(int argc,char**argv){ n=atoi(argv[1]); k=atoi(argv[2]); int restarts=atoi(argv[3]); long steps=atol(argv[4]); unsigned seed=argc>5?atoi(argv[5]):1;
  mt19937_64 rng(seed); uniform_real_distribution<double> U(0,1); L.resize(n,n); A.assign(n,vector<int>(n,0));
  double gbest=-1; string gbestg; int found=0;
  for(int r=0;r<restarts;r++){ double p=0.1+0.8*U(rng); for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int b=U(rng)<p; A[i][j]=A[j][i]=b;}
    double cur=f(), best=cur; double T0=0.02;
    for(long s=0;s<steps;s++){ double T=T0*(1.0-(double)s/steps)+1e-6; int i=rng()%n,j=rng()%n; if(i==j) continue; A[i][j]^=1;A[j][i]^=1; double v=f();
      if(v>=cur||U(rng)<exp((v-cur)/T)){ cur=v; if(cur>best) best=cur; if(cur>1-1e-9){ if(cur>1+1e-9 || !charok()){ printf("HIT n=%d k=%d f=%.15g %s shape=%d\n",n,k,cur,g6().c_str(),(int)charok()); fflush(stdout); found++; if(found>20) return 0; } } }
      else { A[i][j]^=1;A[j][i]^=1; } }
    if(best>gbest){gbest=best;}
  }
  printf("DONE n=%d k=%d best=%.15g\n",n,k,gbest);
}
