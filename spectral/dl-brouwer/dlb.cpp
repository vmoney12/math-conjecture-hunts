// distance Laplacian Brouwer analog: U_r(G) <= W(G) + C(r+2,3). Read graph6 (connected). Report violations and closest margin per r.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(){ string s; long cnt=0,viol=0; double bestm=-1e18; string bestg; int bestr=0;
 while(getline(cin,s)){ if(s.empty())continue; int n=s[0]-63; vector<vector<int>>D(n,vector<int>(n,1000));
  int k=0; const char*p=s.c_str()+1; for(int j=1;j<n;j++)for(int i=0;i<j;i++){int v=((p[k/6]-63)>>(5-k%6))&1;k++; if(v)D[i][j]=D[j][i]=1;}
  for(int i=0;i<n;i++)D[i][i]=0; for(int w=0;w<n;w++)for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(D[i][w]+D[w][j]<D[i][j])D[i][j]=D[i][w]+D[w][j];
  Eigen::MatrixXd L(n,n); long W=0; for(int i=0;i<n;i++){long t=0; for(int j=0;j<n;j++){t+=D[i][j]; L(i,j)=-D[i][j];} L(i,i)=t; W+=t;} W/=2;
  Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(L,Eigen::EigenvaluesOnly); auto ev=es.eigenvalues(); // ascending
  double U=0; cnt++; bool v=false;
  for(int r=1;r<=n;r++){ U+=ev(n-r); double rhs=W+ (double)(r+2)*(r+1)*r/6; double mg=U-rhs;
    if(mg>1e-9){ if(!v){viol++; v=true;} if(viol<=40) printf("VIOL %s n=%d r=%d U=%.6f W=%ld rhs=%.1f\n",s.c_str(),n,r,U,W,rhs);} 
    if(mg>bestm){bestm=mg;bestg=s;bestr=r;} }
 }
 printf("graphs=%ld violating=%ld max margin=%.6f at %s r=%d\n",cnt,viol,bestm,bestg.c_str(),bestr);
}
