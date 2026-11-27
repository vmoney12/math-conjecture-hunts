// Distance energy ED(G)=sum |eig(D)| for connected graphs (graph6 on stdin).
// Per m: max ED with graphs (ties within 1e-9, up to 20 kept), min slack of Conj 3, and Conj 5/6 slack.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(){ string line; int n=0; map<int,double> mx; map<int,vector<string>> mxg; map<int,long long> cnt;
  double c3=1e300; string g3; double c5=1e300; string g5; double c6=1e300; string g6; double c2=-1e300; string g2;
  vector<double> dist; 
  while(getline(cin,line)){ if(line.empty())continue; n=line[0]-63; vector<int> adj(n,0); int bit=0; size_t pos=1; int val=0, m=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit==0){val=line[pos++]-63;bit=6;} bit--; if((val>>bit)&1){adj[i]|=1<<j;adj[j]|=1<<i;m++;}}
    Eigen::MatrixXd D(n,n);
    for(int s=0;s<n;s++){ vector<int> d(n,-1); d[s]=0; int fr=1<<s, seen=1<<s, lev=0; while(fr){ lev++; int nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=adj[i]; nf&=~seen; for(int i=0;i<n;i++) if(nf>>i&1) d[i]=lev; seen|=nf; fr=nf;} for(int i=0;i<n;i++) D(s,i)=d[i]; }
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(D,Eigen::EigenvaluesOnly); double ed=0; for(int i=0;i<n;i++) ed+=fabs(es.eigenvalues()(i));
    cnt[m]++;
    auto it=mx.find(m); if(it==mx.end()||ed>it->second+1e-9){ mx[m]=ed; mxg[m].assign(1,line);} else if(fabs(ed-it->second)<=1e-9 && mxg[m].size()<20) mxg[m].push_back(line);
    double s3=ed-4.0*(n-1-(double)m/n); if(s3<c3){c3=s3;g3=line;}
    if(2*m>=(n-2)*(n-3) && 2*m<=n*(n-3)){ double b5=4.0*n*(n*n-2*m-n)/(n*n-2.0*m); double s=b5-ed; if(s<c5){c5=s;g5=line;} }
    if(2*m>=n*(n-3)){ double b6=2.0*(n-1)+(n*(n-1)/2.0-m)*(5.0*n+6)/(3.0*n); double s=b6-ed; if(s<c6){c6=s;g6=line;} }
    if(ed>c2){c2=ed;g2=line;}
  }
  printf("n=%d maxED=%.10f %s\n",n,c2,g2.c_str());
  printf("conj3 minslack=%.10f %s\n",c3,g3.c_str());
  printf("conj5 minslack=%.10f %s\n",c5,g5.c_str());
  printf("conj6 minslack=%.10f %s\n",c6,g6.c_str());
  for(auto&p:mx){ printf("m=%d count=%lld maxED=%.10f",p.first,cnt[p.first],p.second); for(auto&g:mxg[p.first]) printf(" %s",g.c_str()); printf("\n"); }
}
