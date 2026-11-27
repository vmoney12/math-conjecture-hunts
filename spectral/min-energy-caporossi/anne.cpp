// anneal: minimise energy over connected graphs with n vertices, m edges. args: n m restarts steps seed
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int n,m; mt19937_64 rng;
double energy(const vector<vector<int>>&A){Eigen::MatrixXd M(n,n);for(int i=0;i<n;i++)for(int j=0;j<n;j++)M(i,j)=A[i][j];
 Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(M,Eigen::EigenvaluesOnly);return es.eigenvalues().cwiseAbs().sum();}
bool conn(const vector<vector<int>>&A){vector<int>s(n,0);vector<int>st{0};s[0]=1;int c=1;while(!st.empty()){int u=st.back();st.pop_back();for(int v=0;v<n;v++)if(A[u][v]&&!s[v]){s[v]=1;c++;st.push_back(v);}}return c==n;}
vector<vector<int>> Sgraph(){vector<vector<int>>A(n,vector<int>(n,0));auto e=[&](int a,int b){A[a][b]=A[b][a]=1;};for(int i=1;i<n;i++)e(0,i);for(int t=2;t<2+m-n+1;t++)e(1,t);return A;}
vector<vector<int>> Bgraph(){auto A=Sgraph();/* S_{n,m+1} minus v1v2 */ A[1][2+m-n+1]=A[2+m-n+1][1]=1; A[0][1]=A[1][0]=0; return A;}
string g6(const vector<vector<int>>&A){string s(1,char(n+63));int k=0,acc=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){acc=acc*2+A[i][j];k++;if(k==6){s+=char(acc+63);k=0;acc=0;}}if(k){acc<<=(6-k);s+=char(acc+63);}return s;}
int main(int argc,char**argv){n=atoi(argv[1]);m=atoi(argv[2]);int R=atoi(argv[3]);long steps=atol(argv[4]);rng.seed(atol(argv[5]));
 double eS=energy(Sgraph()), eB=(m+1<=n-1+ (n-2) )?energy(Bgraph()):1e9; double ref=min(eS,eB);
 double best=1e18; vector<vector<int>>bestA;
 for(int r=0;r<R;r++){
  vector<vector<int>>A;
  if(r==0)A=Sgraph(); else if(r==1)A=Bgraph(); else { // random connected: random spanning tree + random edges
    A.assign(n,vector<int>(n,0)); vector<int>p(n);iota(p.begin(),p.end(),0);shuffle(p.begin(),p.end(),rng);
    for(int i=1;i<n;i++){int j=rng()%i;A[p[i]][p[j]]=A[p[j]][p[i]]=1;}
    int e=n-1; while(e<m){int a=rng()%n,b=rng()%n;if(a!=b&&!A[a][b]){A[a][b]=A[b][a]=1;e++;}}
  }
  double E=energy(A); double T0=(r<2)?0.05:0.5;
  for(long s=0;s<steps;s++){
    double T=T0*(1.0-(double)s/steps)+1e-4;
    vector<pair<int,int>>E1,E0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)(A[i][j]?E1:E0).push_back({i,j});
    auto [a,b]=E1[rng()%E1.size()]; auto [c,d]=E0[rng()%E0.size()];
    A[a][b]=A[b][a]=0;A[c][d]=A[d][c]=1;
    if(!conn(A)){A[a][b]=A[b][a]=1;A[c][d]=A[d][c]=0;continue;}
    double En=energy(A);
    if(En<E||exp((E-En)/T)>(double)(rng()%1000000)/1e6){E=En;if(E<best-1e-12){best=E;bestA=A;}}
    else{A[a][b]=A[b][a]=1;A[c][d]=A[d][c]=0;}
  }
 }
 printf("n=%d m=%d S=%.9f B=%.9f best=%.9f gap=%.9f %s\n",n,m,eS,eB,best,ref-best,g6(bestA).c_str());
}
