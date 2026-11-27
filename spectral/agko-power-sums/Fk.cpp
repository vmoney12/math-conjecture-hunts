// F_k(t) = sum_q q^{2k+1}/(q+t) - sum_mu mu^{2k+1}/(mu+t); report min of F_k(t)/sum_q q^{2k+1}/(q+t) over t, k=1..5
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(){ string line; map<int,long long> neg; map<int,pair<double,string>> mn; map<int,double> mnt; long long tot=0;
  vector<double> T; for(int i=0;i<=300;i++) T.push_back(pow(10.0,-4+i*8.0/300));
  while(getline(cin,line)){ if(line.empty())continue; int n=line[0]-63; vector<vector<int>> adj(n);
    Eigen::MatrixXd L=Eigen::MatrixXd::Zero(n,n),Q=L; int bit=0; size_t pos=1; int val=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit==0){val=line[pos++]-63;bit=6;} bit--; if((val>>bit)&1){adj[i].push_back(j);adj[j].push_back(i);L(i,j)=L(j,i)=-1;Q(i,j)=Q(j,i)=1;}}
    for(int i=0;i<n;i++){L(i,i)=adj[i].size();Q(i,i)=adj[i].size();}
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> eL(L,Eigen::EigenvaluesOnly),eQ(Q,Eigen::EigenvaluesOnly);
    if(eQ.eigenvalues()(0)<1e-9) continue; tot++;
    for(int k=1;k<=5;k++){ bool ng=false; for(double t:T){ double F=0,s=0; for(int i=0;i<n;i++){ double q=eQ.eigenvalues()(i), m=max(0.0,eL.eigenvalues()(i)); double a=pow(q,2*k+1)/(q+t), b=pow(m,2*k+1)/(m+t); F+=a-b; s+=a;} double r=F/s;
        if(!mn.count(k)||r<mn[k].first){mn[k]={r,line};mnt[k]=t;} if(r<-1e-10) ng=true;} if(ng) neg[k]++; } }
  printf("nonbip graphs %lld\n",tot); for(auto&p:mn) printf("k=%d graphs with F_k<0 somewhere %lld; min F/S %.4e at t=%.3g %s\n",p.first,neg[p.first],p.second.first,mnt[p.first],p.second.second.c_str());
}
