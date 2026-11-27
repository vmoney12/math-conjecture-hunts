// For each graph: chromatic number chi, least eigenvalue ln, lambda3.
// (1) min ln per chi with ties; (2) Tang-Elphick Conj 6.1 slack; (3) graphs with lambda3 = n/3-1.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int n; unsigned nb[64];
int bestc; int col[64];
bool colorable(int v,int k,const vector<int>&ord){ if(v==n) return true; int u=ord[v];
  for(int c=0;c<k;c++){ bool ok=true; for(int w=0;w<n;w++) if((nb[u]>>w&1) && col[w]==c){ok=false;break;} if(ok){col[u]=c; if(colorable(v+1,k,ord)) return true; col[u]=-1;} if(c>=v) break; } return false; }
int chromatic(){ vector<int> ord(n); iota(ord.begin(),ord.end(),0); sort(ord.begin(),ord.end(),[&](int a,int b){return __builtin_popcount(nb[a])>__builtin_popcount(nb[b]);});
  // better ordering: BFS-ish by degree is fine for n<=10
  for(int k=1;k<=n;k++){ fill(col,col+n,-1); if(colorable(0,k,ord)) return k;} return n; }
int main(){
  string line; map<int,pair<double,vector<string>>> mn; double worst6=-1e18; string w6; long cnt=0; vector<string> l3;
  while(getline(cin,line)){
    if(line.empty())continue; const char*s=line.c_str(); n=s[0]-63; int bit=0,pos=1; for(int i=0;i<n;i++)nb[i]=0; int m=0;
    Eigen::MatrixXd A=Eigen::MatrixXd::Zero(n,n);
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int v=s[pos]-63;int b=(v>>(5-bit))&1;if(++bit==6){bit=0;pos++;} if(b){A(i,j)=A(j,i)=1;nb[i]|=1u<<j;nb[j]|=1u<<i;m++;}}
    cnt++;
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(A,Eigen::EigenvaluesOnly); auto ev=es.eigenvalues();
    double ln=ev(0), l3v= n>=3? ev(n-3):0;
    if(n%3==0 && fabs(l3v-(n/3.0-1))<1e-8) l3.push_back(line);
    if(m==0) continue;
    int c=chromatic();
    auto &e=mn[c]; if(e.second.empty()||ln<e.first-1e-9){e.first=ln;e.second.clear();e.second.push_back(line);} else if(fabs(ln-e.first)<=1e-9) e.second.push_back(line);
    double L2=ln*ln, t=m+1-L2; double disc=t*t-4*(L2-1)*(L2-m); double rhs= t+sqrt(max(disc,0.0)); double slack=c*(c-1)-rhs;
    if(disc<-1e-9) printf("NEGDISC %s\n",line.c_str());
    if(slack>worst6){worst6=slack;w6=line;}
    if(slack>1e-9) printf("VIOL61 %s chi=%d slack=%.6f\n",line.c_str(),c,slack);
  }
  printf("count %ld\n",cnt);
  for(auto&[c,e]:mn){printf("chi=%d min_ln=%.10f ties=%zu:",c,e.first,e.second.size()); for(size_t i=0;i<e.second.size()&&i<4;i++)printf(" %s",e.second[i].c_str()); printf("\n");}
  printf("Conj6.1 max slack %.10f at %s\n",worst6,w6.c_str());
  printf("lambda3=n/3-1 graphs: %zu\n",l3.size()); for(auto&g:l3)printf("  L3 %s\n",g.c_str());
}
