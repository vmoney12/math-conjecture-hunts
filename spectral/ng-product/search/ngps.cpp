// Test Chen-Guo-Li-Wang Conjecture 20: mu_k(G) mu_k(Gbar) <= n(n-k), 1<=k<=3n/4,
// equality iff G or Gbar = K_k v H, H on n-k vertices with >= k+1 components.
// Reads graph6 on stdin. Uses mu_k(Gbar) = n - mu_{n-k}(G) for 1<=k<=n-1.
#include <Eigen/Dense>
#include <cstdio>
#include <cstring>
#include <string>
#include <vector>
#include <cmath>
#include <iostream>
using namespace std;
typedef unsigned long long u64;
int n; u64 adj[64];
bool parse(const string& s){ n=s[0]-63; for(int i=0;i<n;i++)adj[i]=0; int bit=0; size_t p=1;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int c=s[p+bit/6]-63; int b=(c>>(5-bit%6))&1; if(b){adj[i]|=1ULL<<j;adj[j]|=1ULL<<i;} bit++; } return true;}
int comps(const u64* a,u64 mask){ int c=0; u64 left=mask; while(left){ u64 st=left&(-left), seen=st, fr=st; while(fr){ int v=__builtin_ctzll(fr); fr&=fr-1; u64 nb=a[v]&mask&~seen; seen|=nb; fr|=nb;} left&=~seen; c++;} return c;}
bool shape(const u64* a,int k){ u64 all=(n==64)?~0ULL:((1ULL<<n)-1); u64 S=0; for(int v=0;v<n;v++) if(__builtin_popcountll(a[v])==n-1) S|=1ULL<<v;
  if(__builtin_popcountll(S)!=k) return false; return comps(a,all&~S)>=k+1; }
bool charok(int k){ u64 b[64]; u64 all=(1ULL<<n)-1; for(int v=0;v<n;v++) b[v]=all&~adj[v]&~(1ULL<<v); return shape(adj,k)||shape(b,k);}
int main(int argc,char**argv){
  int cs=(argc>1)?atoi(argv[1]):-1; string line; long long cnt=0; int K=0; vector<double> best; vector<long long> eqok, eqbad, viol; vector<double> second;
  Eigen::MatrixXd L; Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es;
  while(getline(cin,line)){ if(line.empty())continue; parse(line); if(cs>=0){ for(int i=cs;i<n;i++)for(int j=cs;j<n;j++) if(i!=j) adj[i]|=1ULL<<j; }
    if(cnt==0){ K=(3*n)/4; best.assign(K+1,-1e18); second.assign(K+1,-1e18); eqok.assign(K+1,0); eqbad.assign(K+1,0); viol.assign(K+1,0); L.resize(n,n);}
    cnt++;
    L.setZero(); for(int i=0;i<n;i++){ L(i,i)=__builtin_popcountll(adj[i]); u64 m=adj[i]; while(m){int j=__builtin_ctzll(m); m&=m-1; L(i,j)=-1;} }
    es.compute(L,Eigen::EigenvaluesOnly); const Eigen::VectorXd& ev=es.eigenvalues(); // ascending
    // mu_k(G) = ev[n-k]; mu_{n-k}(G) = ev[k]
    for(int k=1;k<=K;k++){ double mk=ev[n-k]; double mkb=n-ev[k]; if(k==n) mkb=0; double P=mk*mkb; double g=P-(double)n*(n-k);
      if(g>best[k]) best[k]=g;
      if(g>1e-7){ viol[k]++; if(viol[k]<=3) { string s; s+=char(n+63); int bit=0,c=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){ c=(c<<1)|(int)((adj[i]>>j)&1); if(++bit==6){s+=char(c+63);bit=0;c=0;} } if(bit){c<<=(6-bit); s+=char(c+63);} printf("VIOL k=%d gap=%.12g %s\n",k,g,s.c_str()); } }
      else if(g>-1e-7){ if(charok(k)) eqok[k]++; else { eqbad[k]++; if(eqbad[k]<=3) printf("EQBAD k=%d gap=%.3g %s\n",k,g,line.c_str()); } }
      else if(g>second[k]) second[k]=g;
    }
  }
  fprintf(stderr,"n=%d graphs=%lld\n",n,cnt);
  for(int k=1;k<=K;k++) printf("SUM n=%d k=%d maxgap=%.12g eq_ok=%lld eq_bad=%lld viol=%lld best_noneq=%.12g\n",n,k,best[k],eqok[k],eqbad[k],viol[k],second[k]);
}
