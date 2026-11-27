// Input: graph6 of H (complement). G = complement of H, must be connected.
// Compute distance spectral radius of G. Compare with reference value ref (argv[1]).
#include <Eigen/Dense>
#include <iostream>
#include <string>
#include <cstdio>
#include <vector>
using namespace std; using namespace Eigen;
int main(int argc,char**argv){ double ref=atof(argv[1]); string s; double best=1e18; string bs; long cnt=0,below=0;
  while(getline(cin,s)){ if(s.empty())continue; int n=s[0]-63; vector<vector<int>> H(n,vector<int>(n,0)); int bit=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int c=s[1+bit/6]-63;int b=(c>>(5-bit%6))&1;bit++; if(b)H[i][j]=H[j][i]=1;}
    MatrixXd D(n,n); bool conn=true;
    for(int u=0;u<n&&conn;u++){ vector<int> d(n,-1); d[u]=0; vector<int> q={u};
      for(size_t h=0;h<q.size();h++){int x=q[h]; for(int y=0;y<n;y++) if(y!=x && !H[x][y] && d[y]<0){d[y]=d[x]+1;q.push_back(y);} }
      for(int v=0;v<n;v++){ if(d[v]<0){conn=false;break;} D(u,v)=d[v]; } }
    if(!conn) continue; cnt++;
    SelfAdjointEigenSolver<MatrixXd> es(D,EigenvaluesOnly); double r=es.eigenvalues()(n-1);
    if(r<best){best=r;bs=s;} if(r<ref-1e-9) below++;
  }
  printf("connected %ld  min rho %.12f at H=%s  ref %.12f  below_ref %ld\n",cnt,best,bs.c_str(),ref,below);
}
