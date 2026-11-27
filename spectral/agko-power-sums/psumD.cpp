// Like psumC but skips odd cycles, uses double exp/log, 50-point grid, keeps 5 smallest f'(2k)/S per k.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(){
  string line; long long cnt=0,nb=0,negs=0;
  map<int,vector<pair<double,string>>> best; map<int,pair<double,string>> gmin; map<int,double> gminA; map<int,long long> kc;
  while(getline(cin,line)){
    if(line.empty()) continue; cnt++;
    int n=line[0]-63; vector<vector<int>> adj(n);
    Eigen::MatrixXd L=Eigen::MatrixXd::Zero(n,n),Q=L;
    int bit=0; size_t pos=1; int val=0, m=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){
      if(bit==0){ val=line[pos++]-63; bit=6;}
      bit--; if((val>>bit)&1){ adj[i].push_back(j); adj[j].push_back(i); m++;
        L(i,j)=L(j,i)=-1; Q(i,j)=Q(j,i)=1; }
    }
    bool cyc=(m==n); for(int i=0;i<n;i++){ L(i,i)=adj[i].size(); Q(i,i)=adj[i].size(); if(adj[i].size()!=2) cyc=false;}
    if(cyc) continue;
    int og=INT_MAX;
    for(int s=0;s<n;s++){ vector<int> d(n,-1); d[s]=0; deque<int> qu{s};
      while(!qu.empty()){int u=qu.front();qu.pop_front(); for(int v:adj[u]){ if(d[v]<0){d[v]=d[u]+1;qu.push_back(v);} else if(d[v]==d[u]) og=min(og,2*d[u]+1);} } }
    if(og==INT_MAX) continue;
    nb++;
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> eL(L,Eigen::EigenvaluesOnly), eQ(Q,Eigen::EigenvaluesOnly);
    vector<double> lm,lq; for(int i=0;i<n;i++){ double a=eL.eigenvalues()(i), b=eQ.eigenvalues()(i); if(a>1e-9) lm.push_back(log(a)); if(b>1e-9) lq.push_back(log(b));}
    for(int k=2;2*k+1<=og && k<=6;k++){
      kc[k]++;
      double A=2*k, dp=0, sc=0;
      for(double x:lq){ double p=exp(A*x); dp+=p*x; sc+=p;} for(double x:lm) dp-=exp(A*x)*x;
      double r=dp/sc; auto &B=best[k]; B.push_back({r,line}); sort(B.begin(),B.end()); if(B.size()>5) B.pop_back();
      for(int t=1;t<50;t++){ double a=A+t/50.0, s=0,ss=0; for(double x:lq){ double p=exp(a*x); s+=p; ss+=p;} for(double x:lm) s-=exp(a*x);
        double rr=s/ss; if(!gmin.count(k)||rr<gmin[k].first){gmin[k]={rr,line};gminA[k]=a;}
        if(s<0){ negs++; if(negs<30) printf("NEG k=%d a=%.3f f=%.6e %s og=%d\n",k,a,s,line.c_str(),og);} }
    }
  }
  printf("graphs %lld nonbip-noncycle %lld negs %lld\n",cnt,nb,negs);
  for(auto&p:kc){int k=p.first; printf("k=%d count %lld gridmin %.4e at %.2f %s; smallest f'(2k)/S:",k,p.second,gmin[k].first,gminA[k],gmin[k].second.c_str()); for(auto&b:best[k]) printf(" %.4e %s",b.first,b.second.c_str()); printf("\n");}
}
