// Aouchiche-Hansen distance signless Laplacian conjectures 4.2-4.7 (LMA 64 (2016)).
// DQ = Diag(Tr) + D. Per m: max d1 with ties (up to 20). Overall max d2 (Conj 4.5). Trees: min d1, min d2. Unicyclic: min/max d1, min/max d2.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
struct Track{ double v; vector<string> g; bool isMax; Track(bool mx):v(mx?-1e300:1e300),isMax(mx){}
  void add(double x,const string&s){ if(isMax? x>v+1e-9 : x<v-1e-9){v=x;g.assign(1,s);} else if(fabs(x-v)<=1e-9 && g.size()<20) g.push_back(s);} };
int main(){ string line; int n=0; map<int,Track*> mx1; map<int,long long> cnt;
  Track d2max(true), t1min(false), t2min(false), u1min(false), u1max(true), u2min(false), u2max(true), any1max(true);
  while(getline(cin,line)){ if(line.empty())continue; n=line[0]-63; vector<int> adj(n,0); int bit=0; size_t pos=1; int val=0, m=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit==0){val=line[pos++]-63;bit=6;} bit--; if((val>>bit)&1){adj[i]|=1<<j;adj[j]|=1<<i;m++;}}
    Eigen::MatrixXd Q(n,n);
    for(int s=0;s<n;s++){ vector<int> d(n,-1); d[s]=0; int fr=1<<s, seen=1<<s, lev=0; while(fr){ lev++; int nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=adj[i]; nf&=~seen; for(int i=0;i<n;i++) if(nf>>i&1) d[i]=lev; seen|=nf; fr=nf;}
      double tr=0; for(int i=0;i<n;i++){ Q(s,i)=d[i]; tr+=d[i]; } Q(s,s)=tr; }
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(Q,Eigen::EigenvaluesOnly); double l1=es.eigenvalues()(n-1), l2=es.eigenvalues()(n-2);
    cnt[m]++; if(!mx1.count(m)) mx1[m]=new Track(true); mx1[m]->add(l1,line);
    d2max.add(l2,line); any1max.add(l1,line);
    if(m==n-1){ t1min.add(l1,line); t2min.add(l2,line); }
    if(m==n){ u1min.add(l1,line); u1max.add(l1,line); u2min.add(l2,line); u2max.add(l2,line); }
  }
  auto pr=[&](const char*name,Track&t){ printf("%s %.10f",name,t.v); for(auto&g:t.g) printf(" %s",g.c_str()); printf("\n"); };
  printf("n=%d\n",n); pr("max_d1",any1max); pr("max_d2",d2max); pr("tree_min_d1",t1min); pr("tree_min_d2",t2min);
  pr("uni_min_d1",u1min); pr("uni_max_d1",u1max); pr("uni_min_d2",u2min); pr("uni_max_d2",u2max);
  for(auto&p:mx1){ printf("m=%d count=%lld maxd1=%.10f",p.first,cnt[p.first],p.second->v); for(auto&g:p.second->g) printf(" %s",g.c_str()); printf("\n"); }
}
