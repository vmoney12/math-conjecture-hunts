// For each connected cubic graph (graph6 on stdin): Laplacian lambda2, diameter D, girth g.
// Kolokolnikov Conj 4.5(a): lambda2 <= 3 - 2^{3/2} cos(pi/D). Per (D): count, violations, max lambda2 (graph), first violator.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(){
  string s; map<int,long> cnt,viol; map<int,double> best; map<int,string> bestg, firstv; map<int,int> bestgirth;
  long tot=0; int N=0;
  while(getline(cin,s)){
    if(s.empty())continue; const char*p=s.c_str(); int n=p[0]-63; p++; N=n;
    vector<vector<int>> adj(n); Eigen::MatrixXd L=Eigen::MatrixXd::Zero(n,n);
    int k=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){int byte=p[k/6]-63; int bit=(byte>>(5-k%6))&1; k++; if(bit){adj[i].push_back(j);adj[j].push_back(i);L(i,j)=L(j,i)=-1;}}
    for(int i=0;i<n;i++)L(i,i)=adj[i].size();
    int D=0,g=INT_MAX;
    for(int s0=0;s0<n;s0++){vector<int>d(n,-1),par(n,-1);d[s0]=0;deque<int>q{s0};while(!q.empty()){int u=q.front();q.pop_front();for(int v:adj[u]){if(d[v]<0){d[v]=d[u]+1;par[v]=u;q.push_back(v);}else if(par[u]!=v){g=min(g,d[u]+d[v]+1);}}}for(int i=0;i<n;i++)D=max(D,d[i]);}
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(L,Eigen::EigenvaluesOnly); double l2=es.eigenvalues()[1];
    double b=3-pow(2,1.5)*cos(M_PI/D); tot++; cnt[D]++;
    if(l2>b+1e-9){viol[D]++; if(!firstv.count(D))firstv[D]=s;}
    if(!best.count(D)||l2>best[D]+1e-12){best[D]=l2;bestg[D]=s;bestgirth[D]=g;}
  }
  printf("n=%d total=%ld\n",N,tot);
  for(auto&[D,c]:cnt) printf("D=%d count=%ld bound=%.6f violations=%ld max_lambda2=%.6f girth=%d %s first_violator=%s\n",D,c,3-pow(2,1.5)*cos(M_PI/D),viol[D],best[D],bestgirth[D],bestg[D].c_str(),firstv.count(D)?firstv[D].c_str():"-");
}
