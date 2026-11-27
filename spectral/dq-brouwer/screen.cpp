// screen U_k <= W + C(k+2,3) over graph6 on stdin. Build: g++ -O2 -I/usr/include/eigen3 -DSIGN=1 (signless DQ) or -DSIGN=-1 (DL)
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(int argc,char**argv){
  string s; double best=1e18; string bg; int br=-1; long cnt=0,neg=0;
  while(getline(cin,s)){
    if(s.empty())continue; int n=s[0]-63; vector<vector<int>>adj(n);
    int k=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){int c=s[1+k/6]-63; if(c>>(5-k%6)&1){adj[i].push_back(j);adj[j].push_back(i);} k++;}
    vector<vector<int>>d(n,vector<int>(n,-1));
    for(int a=0;a<n;a++){queue<int>q;q.push(a);d[a][a]=0;while(!q.empty()){int u=q.front();q.pop();for(int v:adj[u])if(d[a][v]<0){d[a][v]=d[a][u]+1;q.push(v);}}}
    Eigen::MatrixXd M(n,n); double W=0;
    for(int i=0;i<n;i++){double t=0;for(int j=0;j<n;j++){t+=d[i][j];M(i,j)=SIGN*d[i][j];}M(i,i)=t;W+=t;} W/=2;
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(M,Eigen::EigenvaluesOnly);
    auto ev=es.eigenvalues(); double U=0; cnt++; bool bad=false;
    for(int r=1;r<=n;r++){U+=ev(n-r); double c=(double)(r+2)*(r+1)*r/6; double sl=W+c-U; if(sl<best){best=sl;bg=s;br=r;} if(sl<-1e-9){bad=true; printf("VIOL %s r=%d slack=%.6f\n",s.c_str(),r,sl);} }
    if(bad)neg++;
  }
  printf("count %ld neg %ld min slack %.6f at %s r=%d\n",cnt,neg,best,bg.c_str(),br);
}
