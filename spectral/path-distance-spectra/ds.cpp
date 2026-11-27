// For every connected graph read as graph6 (order n), flag graphs whose D, D^L, D^Q or
// normalized distance Laplacian spectrum equals that of a named target graph on n vertices.
// Targets: P_n, C_n, star, K_n - e, K_{a,n-a} (all a), wheel, fan K_1 v P_{n-1}.
// Filter by moments, then full eigenvalues (Eigen) compared within 1e-7.
#include <Eigen/Dense>
#include <cstdio>
#include <string>
#include <vector>
#include <iostream>
#include <cmath>
using namespace std;
typedef unsigned long long u64;
int n;
struct Inv { long long sd2, st, st2; double nd2; long long d3, l3, q3; };
static int dd[64][64]; static long long tt[64];
void dist(const u64* adj){
  for(int s=0;s<n;s++){ u64 seen=1ULL<<s, fr=seen; int lev=0; for(int v=0;v<n;v++) dd[s][v]=-1; dd[s][s]=0;
    while(fr){ lev++; u64 nx=0; u64 f=fr; while(f){int v=__builtin_ctzll(f); f&=f-1; nx|=adj[v];} nx&=~seen; seen|=nx; fr=nx; u64 g=nx; while(g){int v=__builtin_ctzll(g); g&=g-1; dd[s][v]=lev;} } }
  for(int i=0;i<n;i++){ long long s=0; for(int j=0;j<n;j++) s+=dd[i][j]; tt[i]=s; }
}
Inv inv2(){ Inv I; I.sd2=0; I.st=0; I.st2=0; I.nd2=0; for(int i=0;i<n;i++){ I.st+=tt[i]; I.st2+=tt[i]*tt[i]; for(int j=0;j<n;j++){ I.sd2+=(long long)dd[i][j]*dd[i][j]; if(i!=j) I.nd2+=(double)dd[i][j]*dd[i][j]/((double)tt[i]*tt[j]); } } return I; }
// M_k: 0=D,1=DL,2=DQ,3=normalized (symmetric form I - T^-1/2 D T^-1/2)
Eigen::MatrixXd mat(int k){ Eigen::MatrixXd M(n,n); for(int i=0;i<n;i++)for(int j=0;j<n;j++){ double v=dd[i][j];
  if(k==0) M(i,j)=v; else if(k==1) M(i,j)=(i==j? (double)tt[i] : -v); else if(k==2) M(i,j)=(i==j?(double)tt[i]:v); else M(i,j)=(i==j?1.0:-v/sqrt((double)tt[i]*tt[j])); }
  return M; }
struct Target { string name; Inv I; Eigen::VectorXd sp[4]; };
vector<Target> T;
void addTarget(const string& name, const vector<pair<int,int>>& E){ u64 a[64]={0}; for(auto&e:E){a[e.first]|=1ULL<<e.second; a[e.second]|=1ULL<<e.first;} dist(a);
  Target t; t.name=name; t.I=inv2(); Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es; for(int k=0;k<4;k++){ es.compute(mat(k),Eigen::EigenvaluesOnly); t.sp[k]=es.eigenvalues(); } T.push_back(t); }
void parse(const string& s,u64* adj){ for(int i=0;i<n;i++)adj[i]=0; int bit=0; size_t p=1;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int c=s[p+bit/6]-63; int b=(c>>(5-bit%6))&1; if(b){adj[i]|=1ULL<<j;adj[j]|=1ULL<<i;} bit++; } }
int main(int argc,char**argv){
  string line; long long cnt=0; u64 adj[64]; Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es; long long nfull=0;
  while(getline(cin,line)){ if(line.empty())continue; if(cnt==0){ n=line[0]-63;
      vector<pair<int,int>> E; for(int i=0;i+1<n;i++)E.push_back({i,i+1}); addTarget("P",E);
      E.push_back({n-1,0}); addTarget("C",E);
      E.clear(); for(int i=1;i<n;i++)E.push_back({0,i}); addTarget("Star",E);
      E.clear(); for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(!(i==0&&j==1)) E.push_back({i,j}); addTarget("Kn-e",E);
      for(int a=2;a<=n/2;a++){ E.clear(); for(int i=0;i<a;i++)for(int j=a;j<n;j++)E.push_back({i,j}); addTarget("K"+to_string(a)+","+to_string(n-a),E); }
      E.clear(); for(int i=1;i<n;i++){E.push_back({0,i}); E.push_back({i, i==n-1?1:i+1});} addTarget("Wheel",E);
      E.clear(); for(int i=1;i<n;i++){E.push_back({0,i}); if(i<n-1)E.push_back({i,i+1});} addTarget("Fan",E);
    }
    parse(line,adj); cnt++; dist(adj); Inv I=inv2();
    for(auto& t: T){ for(int k=0;k<4;k++){ bool ok;
        if(k==0) ok = (I.sd2==t.I.sd2);
        else if(k==1||k==2) ok = (I.st==t.I.st && I.st2==t.I.st2 && I.sd2==t.I.sd2);
        else ok = fabs(I.nd2-t.I.nd2)<1e-11;
        if(!ok) continue; nfull++;
        es.compute(mat(k),Eigen::EigenvaluesOnly); double md=(es.eigenvalues()-t.sp[k]).cwiseAbs().maxCoeff();
        if(md<1e-7){ const char* mn[4]={"D","DL","DQ","NDL"}; printf("CAND %s %s %s %.2e\n",mn[k],t.name.c_str(),line.c_str(),md); fflush(stdout);} } }
  }
  fprintf(stderr,"n=%d graphs=%lld fullchecks=%lld\n",n,cnt,nfull);
}
