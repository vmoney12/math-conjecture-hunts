// read graph6 lines from stdin; report max lambda_2, all graphs within 1e-9 of max, top distinct values
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(int argc,char**argv){
  int K = argc>1? atoi(argv[1]) : 12;
  string line; long long cnt=0;
  vector<pair<double,string>> top; // distinct values (1e-9) with example + count
  vector<long long> tcount;
  Eigen::MatrixXd A;
  while(getline(cin,line)){
    if(line.empty()) continue;
    const char*p=line.c_str(); int n=p[0]-63; p++;
    A.setZero(n,n); int bit=0, k=0; int val=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){
      if(bit==0){ val=p[k++]-63; bit=6; }
      bit--; if((val>>bit)&1){ A(i,j)=A(j,i)=1; }
    }
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(A, Eigen::EigenvaluesOnly);
    double l2 = es.eigenvalues()(n-1)-es.eigenvalues()(0);
    cnt++;
    // insert into top
    bool placed=false;
    for(size_t t=0;t<top.size();t++) if(fabs(top[t].first-l2)<1e-9){ tcount[t]++; placed=true; break; }
    if(!placed){
      if((int)top.size()<K || l2>top.back().first){
        top.push_back({l2,line}); tcount.push_back(1);
        // sort desc
        vector<int> idx(top.size()); iota(idx.begin(),idx.end(),0);
        sort(idx.begin(),idx.end(),[&](int a,int b){return top[a].first>top[b].first;});
        vector<pair<double,string>> t2; vector<long long> c2;
        for(int i: idx){ t2.push_back(top[i]); c2.push_back(tcount[i]); }
        if((int)t2.size()>K){ t2.resize(K); c2.resize(K);} top=t2; tcount=c2;
      }
    }
  }
  printf("graphs=%lld\n",cnt);
  for(size_t t=0;t<top.size();t++) printf("%.12f count=%lld e.g. %s\n",top[t].first,tcount[t],top[t].second.c_str());
}
