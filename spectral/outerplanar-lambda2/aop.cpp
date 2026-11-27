// Annealing for max lambda_2 over connected outerplanar graphs on n vertices.
// State: triangulation T of the polygon 0..n-1 (maximal outerplanar host) and a connected spanning subset S of E(T).
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int n; mt19937_64 rng;
vector<vector<char>> T,S;
double lam2(){ Eigen::MatrixXd A(n,n); for(int i=0;i<n;i++)for(int j=0;j<n;j++)A(i,j)=S[i][j];
  Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(A,Eigen::EigenvaluesOnly); return es.eigenvalues()(n-2);}
bool conn(){ vector<char> s(n,0); vector<int> st{0}; s[0]=1; int c=1; while(!st.empty()){int u=st.back();st.pop_back(); for(int v=0;v<n;v++) if(S[u][v]&&!s[v]){s[v]=1;c++;st.push_back(v);} } return c==n; }
bool side(int a,int b){ return (b-a+n)%n==1 || (a-b+n)%n==1; }
string g6(){ string s; s+=char(n+63); int k=0,b=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){ b=(b<<1)|S[i][j]; if(++k==6){s+=char(b+63);k=0;b=0;} } if(k){b<<=(6-k);s+=char(b+63);} return s; }
int main(int argc,char**argv){ n=atoi(argv[1]); long steps=atol(argv[2]); int R=atoi(argv[3]); rng.seed(atoi(argv[4])); double T0 = argc>6 ? atof(argv[6]) : 0.3;
 double gbest=-1; string gg;
 for(int r=0;r<R;r++){
  T.assign(n,vector<char>(n,0)); S=T;
  for(int i=0;i<n;i++){ T[i][(i+1)%n]=T[(i+1)%n][i]=1; }
  for(int i=2;i<n-1;i++){ T[0][i]=T[i][0]=1; } // fan triangulation from 0
  // random flips to randomize host
  auto diag=[&](){ vector<pair<int,int>> d; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(T[i][j]&&!side(i,j)) d.push_back({i,j}); return d; };
  auto flip=[&](int a,int b,int&c,int&d){ c=-1;d=-1; for(int x=0;x<n;x++) if(x!=a&&x!=b&&T[a][x]&&T[b][x]){ if(c<0)c=x; else d=x; } };
  for(int k=0;k<10*n;k++){ auto D=diag(); if(D.empty())break; auto [a,b]=D[rng()%D.size()]; int c,d; flip(a,b,c,d); T[a][b]=T[b][a]=0; T[c][d]=T[d][c]=1; }
  // random connected subset: start with all host edges, then delete randomly while connected
  S=T; for(int k=0;k<n;k++){ int a=rng()%n,b=rng()%n; if(a!=b&&S[a][b]){ S[a][b]=S[b][a]=0; if(!conn()) S[a][b]=S[b][a]=1; } }
  if(r==0 && argc>5 && atoi(argv[5])==1 && n%2==0){ int q=n/2; T.assign(n,vector<char>(n,0)); S=T;
    auto te=[&](int a,int b){T[a][b]=T[b][a]=1;}; auto se=[&](int a,int b){S[a][b]=S[b][a]=1;};
    for(int i=0;i<n;i++) te(i,(i+1)%n);
    for(int i=2;i<=q-1;i++) te(0,i); te(0,q); for(int j=q;j<=2*q-3;j++) te(n-1,j);
    for(int i=0;i<n-1;i++) se(i,i+1); for(int i=2;i<=q-1;i++) se(0,i); for(int j=q;j<=2*q-3;j++) se(n-1,j); }
  double cur=lam2(), best=cur; string bg=g6();
  for(long t=0;t<steps;t++){ double temp=T0*(1.0-double(t)/steps)+1e-4;
   int mv=rng()%3;
   if(mv<2){ // toggle a host edge
     int a=rng()%n,b=rng()%n; if(a==b||!T[a][b]) continue;
     S[a][b]^=1; S[b][a]^=1; if(!S[a][b] && !conn()){ S[a][b]=S[b][a]=1; continue; }
     double x=lam2(); if(x>=cur || exp((x-cur)/temp)>uniform_real_distribution<double>(0,1)(rng)){ cur=x; if(cur>best+1e-12){best=cur;bg=g6();} }
     else { S[a][b]^=1; S[b][a]^=1; }
   } else { // flip a diagonal of the host; carry membership in S
     auto D=diag(); if(D.empty()) continue; auto [a,b]=D[rng()%D.size()]; int c,d; flip(a,b,c,d); if(c<0||d<0) continue;
     char in=S[a][b]; char nin = rng()%2; // new diagonal in S or not
     T[a][b]=T[b][a]=0; T[c][d]=T[d][c]=1; S[a][b]=S[b][a]=0; S[c][d]=S[d][c]=nin;
     bool ok=conn(); double x= ok? lam2() : -1e9;
     if(ok && (x>=cur || exp((x-cur)/temp)>uniform_real_distribution<double>(0,1)(rng))){ cur=x; if(cur>best+1e-12){best=cur;bg=g6();} }
     else { T[c][d]=T[d][c]=0; T[a][b]=T[b][a]=1; S[c][d]=S[d][c]=0; S[a][b]=S[b][a]=in; }
   }
  }
  fprintf(stderr,"  n=%d restart %d best %.12f %s\n",n,r,best,bg.c_str()); if(best>gbest){gbest=best;gg=bg;}
 }
 printf("n=%d best=%.12f %s\n",n,gbest,gg.c_str());
}
