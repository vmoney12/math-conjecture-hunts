// Input: graph6 of complement H (e edges). G = complement; skip if disconnected. Conj 5 (n<=e<=2n-3) and Conj 6 (e<=n) slack.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(){ string line; int n=0; double c5=1e300,c6=1e300; string g5,g6; long long tot=0,conn=0; map<int,double> w5;
  while(getline(cin,line)){ if(line.empty())continue; n=line[0]-63; vector<int> adj(n,0); int bit=0; size_t pos=1; int val=0,e=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit==0){val=line[pos++]-63;bit=6;} bit--; if(!((val>>bit)&1)){adj[i]|=1<<j;adj[j]|=1<<i;} else e++; }
    tot++; int m=n*(n-1)/2-e;
    Eigen::MatrixXd D(n,n); bool ok=true;
    for(int s=0;s<n&&ok;s++){ vector<int> d(n,-1); d[s]=0; int fr=1<<s, seen=1<<s, lev=0; while(fr){ lev++; int nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=adj[i]; nf&=~seen; for(int i=0;i<n;i++) if(nf>>i&1) d[i]=lev; seen|=nf; fr=nf;} if(seen!=(1<<n)-1){ok=false;break;} for(int i=0;i<n;i++) D(s,i)=d[i]; }
    if(!ok) continue; conn++;
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(D,Eigen::EigenvaluesOnly); double ed=0; for(int i=0;i<n;i++) ed+=fabs(es.eigenvalues()(i));
    if(e>=n && e<=2*n-3){ double b5=4.0*n*(n*n-2*m-n)/(n*n-2.0*m); double s=b5-ed; if(s<c5){c5=s;g5=line;} if(!w5.count(e)||s<w5[e]) w5[e]=s; }
    if(e<=n){ double b6=2.0*(n-1)+(n*(n-1)/2.0-m)*(5.0*n+6)/(3.0*n); double s=b6-ed; if(s<c6){c6=s;g6=line;} }
  }
  printf("n=%d complements read %lld, connected %lld\nconj5 minslack=%.10f (complement %s)\nconj6 minslack=%.10f (complement %s)\n",n,tot,conn,c5,g5.c_str(),c6,g6.c_str());
  for(auto&p:w5) printf("  e=%d conj5 minslack %.6f\n",p.first,p.second);
}
