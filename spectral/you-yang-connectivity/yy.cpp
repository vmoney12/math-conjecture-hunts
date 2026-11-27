// You–Yang Conj 4: S_a(G)=sum of a-th powers of nonzero Q-eigenvalues. For each connected G, vertex connectivity kappa.
// Output per (kappa): max S_a for a in (0,1) list, min S_a for a in [-1,0) list, with graph.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int n; vector<int> adjm;
bool connAfter(int mask){ // remove vertices in mask; check remaining connected
  int start=-1; for(int i=0;i<n;i++) if(!(mask>>i&1)){start=i;break;} if(start<0) return true;
  int seen=1<<start, fr=1<<start; while(fr){ int nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=adjm[i]; nf&=~seen&~mask; seen|=nf; fr=nf; }
  return (seen|mask)==(1<<n)-1; }
int kappa(){ int full=(1<<n)-1; bool complete=true; for(int i=0;i<n;i++) if(adjm[i]!=(full&~(1<<i))) complete=false; if(complete) return n-1;
  for(int s=0;s<=n-2;s++){ // subsets of size s
    vector<int> idx(n,0); fill(idx.begin(),idx.begin()+s,1); sort(idx.begin(),idx.end()); 
    do{ int mask=0; for(int i=0;i<n;i++) if(idx[i]) mask|=1<<i; if(!connAfter(mask)) return s; } while(next_permutation(idx.begin(),idx.end()));
  } return n-1; }
int main(){ vector<double> al={0.1,0.3,0.5,0.7,0.9,-0.1,-0.3,-0.5,-0.7,-0.9,-1.0};
  map<int,vector<double>> best; map<int,vector<string>> bestg; string line; long long cnt=0;
  while(getline(cin,line)){ if(line.empty()) continue; cnt++; n=line[0]-63; adjm.assign(n,0); Eigen::MatrixXd Q=Eigen::MatrixXd::Zero(n,n);
    int bit=0; size_t pos=1; int val=0; for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit==0){val=line[pos++]-63;bit=6;} bit--; if((val>>bit)&1){adjm[i]|=1<<j; adjm[j]|=1<<i; Q(i,j)=Q(j,i)=1;}}
    for(int i=0;i<n;i++) Q(i,i)=__builtin_popcount(adjm[i]);
    int kp=kappa(); Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(Q,Eigen::EigenvaluesOnly);
    auto &B=best[kp]; auto &BG=bestg[kp]; if(B.empty()){ B.resize(al.size()); BG.resize(al.size()); for(size_t t=0;t<al.size();t++) B[t]= al[t]>0? -1e300: 1e300; }
    for(size_t t=0;t<al.size();t++){ double s=0; for(int i=0;i<n;i++){ double q=es.eigenvalues()(i); if(q>1e-9) s+=pow(q,al[t]); }
      if(al[t]>0? s>B[t]: s<B[t]){B[t]=s;BG[t]=line;} } }
  printf("graphs %lld n=%d\n",cnt,n);
  for(auto&p:best){ printf("kappa=%d",p.first); for(size_t t=0;t<al.size();t++) printf(" a=%.1f:%.10f:%s",al[t],p.second[t],bestg[p.first][t].c_str()); printf("\n"); }
}
