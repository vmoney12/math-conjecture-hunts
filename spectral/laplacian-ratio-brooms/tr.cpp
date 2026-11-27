// Lin-Wang-Cai Conj 5.4 (arXiv 2302.10491): trees, R_L = mu_1 / a(T); max at broom, min at star.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std; int n; unsigned adj[32];
void g6(const char*s){int p=0;n=s[p++]-63;for(int i=0;i<n;i++)adj[i]=0;int bit=6,cur=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(bit==6){cur=s[p++]-63;bit=0;}if((cur>>(5-bit))&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}bit++;}}
int main(){char b[256];double mx=-1,mx2=-1,mn=1e18;string gmx,gmx2,gmn;long c=0;
 while(fgets(b,256,stdin)){b[strcspn(b,"\n")]=0;g6(b);Eigen::MatrixXd L=Eigen::MatrixXd::Zero(n,n);
  for(int i=0;i<n;i++){L(i,i)=__builtin_popcount(adj[i]);for(int j=0;j<n;j++)if(adj[i]>>j&1)L(i,j)=-1;}
  Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(L,Eigen::EigenvaluesOnly);double R=es.eigenvalues()(n-1)/es.eigenvalues()(1);c++;
  if(R>mx+1e-9){mx2=mx;gmx2=gmx;mx=R;gmx=b;} else if(R>mx2+1e-9 && R<mx-1e-9){mx2=R;gmx2=b;}
  if(R<mn-1e-9){mn=R;gmn=b;}}
 printf("n=%d trees=%ld max=%.10f %s second=%.10f %s min=%.10f %s\n",n,c,mx,gmx.c_str(),mx2,gmx2.c_str(),mn,gmn.c_str());}
