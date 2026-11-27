// min spectral radius per dissociation number (input graph6), print all minimisers within 1e-9
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int n; unsigned nb[32]; int best;
void rec(unsigned P,int sz){ if(sz+__builtin_popcount(P)<=best) return; if(!P){best=sz;return;}
  // pick vertex with minimum degree in P
  int v=-1,dv=99; for(unsigned t=P;t;t&=t-1){int u=__builtin_ctz(t); int d=__builtin_popcount(nb[u]&P); if(d<dv){dv=d;v=u;}}
  unsigned Nv=nb[v]&P;
  if(dv==0){ rec(P&~(1u<<v),sz+1); return; }
  // v in S, no S-neighbour
  rec(P&~(1u<<v)&~Nv,sz+1);
  // v in S with one S-neighbour u
  for(unsigned t=Nv;t;t&=t-1){int u=__builtin_ctz(t); rec(P&~(1u<<v)&~Nv&~(1u<<u)&~nb[u],sz+2);}
  // v not in S (only needed if dv>=2; for dv==1 an optimal S contains v)
  if(dv>=2) rec(P&~(1u<<v),sz); }
int main(){ string line; map<int,pair<double,vector<string>>> M;
  while(getline(cin,line)){ const char*s=line.c_str(); n=s[0]-63; int bit=0,pos=1; for(int i=0;i<n;i++)nb[i]=0; Eigen::MatrixXd A=Eigen::MatrixXd::Zero(n,n);
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int v=s[pos]-63;int b=(v>>(5-bit))&1;if(++bit==6){bit=0;pos++;} if(b){A(i,j)=A(j,i)=1;nb[i]|=1u<<j;nb[j]|=1u<<i;}}
    best=0; rec((1u<<n)-1,0); int phi=best;
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(A,Eigen::EigenvaluesOnly); double r=es.eigenvalues()(n-1);
    auto it=M.find(phi); if(it==M.end()){M[phi]={r,{line}};} else { if(r<it->second.first-1e-9){it->second={r,{line}};} else if(fabs(r-it->second.first)<=1e-9) it->second.second.push_back(line);} }
  for(auto&p:M){ printf("phi=%d k=%d rho=%.10f count=%zu",p.first,n-p.first,p.second.first,p.second.second.size()); for(auto&g:p.second.second) printf(" %s",g.c_str()); printf("\n"); } }
