// h(t) = tr(L+t)^-1 - tr(Q+t)^-1 for t>0 ; report graphs with h<0 somewhere (by odd girth)
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(){ string line; long long cnt=0; map<int,long long> neg,tot; map<int,pair<double,string>> mn; map<int,double> mnt;
  vector<double> T; for(int i=0;i<=240;i++) T.push_back(pow(10.0,-3+i*6.0/240));
  while(getline(cin,line)){ if(line.empty())continue; cnt++; int n=line[0]-63; vector<vector<int>> adj(n);
    Eigen::MatrixXd L=Eigen::MatrixXd::Zero(n,n),Q=L; int bit=0; size_t pos=1; int val=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit==0){val=line[pos++]-63;bit=6;} bit--; if((val>>bit)&1){adj[i].push_back(j);adj[j].push_back(i);L(i,j)=L(j,i)=-1;Q(i,j)=Q(j,i)=1;}}
    for(int i=0;i<n;i++){L(i,i)=adj[i].size();Q(i,i)=adj[i].size();}
    int og=INT_MAX; for(int s=0;s<n;s++){vector<int> d(n,-1);d[s]=0;deque<int> qu{s};while(!qu.empty()){int u=qu.front();qu.pop_front();for(int v:adj[u]){if(d[v]<0){d[v]=d[u]+1;qu.push_back(v);}else if(d[v]==d[u])og=min(og,2*d[u]+1);}}}
    if(og==INT_MAX) continue; tot[og]++;
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> eL(L,Eigen::EigenvaluesOnly),eQ(Q,Eigen::EigenvaluesOnly);
    bool ng=false; for(double t:T){ double h=0,s=0; for(int i=0;i<n;i++){h+=1/(eL.eigenvalues()(i)+t)-1/(eQ.eigenvalues()(i)+t); s+=1/(eQ.eigenvalues()(i)+t);} double r=h/s;
      if(!mn.count(og)||r<mn[og].first){mn[og]={r,line};mnt[og]=t;} if(r<-1e-12) ng=true; }
    if(ng) neg[og]++; }
  for(auto&p:tot) printf("og=%d graphs %lld with h<0 somewhere %lld; min h/S %.4e at t=%.3g %s\n",p.first,p.second,neg[p.first],mn[p.first].first,mnt[p.first],mn[p.first].second.c_str());
}
