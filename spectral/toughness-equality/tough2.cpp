// Gu-Haemers bounds (1) t >= mu1*a/(n(mu1-delta)), (2) t >= a/(mu1-a), with the Huang-Das-Zhu (arXiv 2301.02981) Thm 1.3
// equality characterisation G = H v (n-delta)K1, |H| = delta, a(H) >= 2delta - n; and HDZ Thm 1.1 normalized Laplacian bound.
#include <Eigen/Dense>
#include <bits/stdc++.h>
using namespace std;
int n; vector<unsigned> adj;
int comps(unsigned keep){ int c=0; unsigned rem=keep; while(rem){ unsigned s=rem&(-rem), fr=s, seen=s; while(fr){ unsigned nf=0; for(unsigned f=fr; f; f&=f-1){int v=__builtin_ctz(f); nf|=adj[v];} nf&=keep&~seen; seen|=nf; fr=nf;} rem&=~seen; c++; } return c; }
int main(){ string line; long long eq0=0, mm0=0, v0=0, cnt=0, mm1=0, mm2=0, v1=0,v2=0,v3=0, eq1=0, eq2=0, ch=0;
  while(getline(cin,line)){ n=line[0]-63; adj.assign(n,0);
    { vector<int> bits; for(size_t i=1;i<line.size();i++){int v=line[i]-63; for(int b=5;b>=0;b--) bits.push_back((v>>b)&1);} size_t k=0; for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bits[k]){adj[i]|=1u<<j; adj[j]|=1u<<i;} k++; } }
    int delta=n, Delta=0; long long e=0; for(int i=0;i<n;i++){ int d=__builtin_popcount(adj[i]); delta=min(delta,d); Delta=max(Delta,d); e+=d; }
    if(e==(long long)n*(n-1)) continue; cnt++;
    Eigen::MatrixXd L=Eigen::MatrixXd::Zero(n,n), N=Eigen::MatrixXd::Zero(n,n);
    for(int i=0;i<n;i++){ L(i,i)=__builtin_popcount(adj[i]); for(int j=0;j<n;j++) if(adj[i]>>j&1){ L(i,j)=-1; N(i,j)=-1.0/sqrt((double)__builtin_popcount(adj[i])*__builtin_popcount(adj[j])); } N(i,i)=1; }
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(L,Eigen::EigenvaluesOnly); double a=es.eigenvalues()[1], mu1=es.eigenvalues()[n-1];
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> en(N,Eigen::EigenvaluesOnly); double xi1=en.eigenvalues()[n-1], xin1=en.eigenvalues()[1]; double xi=max(fabs(1-xi1),fabs(1-xin1));
    double t=1e9; unsigned full=(1u<<n)-1; for(unsigned U=1;U<full;U++){ int u=__builtin_popcount(U); if(u>=t*n) continue; int c=comps(full&~U); if(c>1) t=min(t,(double)u/c); }
    double b0=a/(mu1-delta);
    double b1=mu1*a/(n*(mu1-delta)), b2=a/(mu1-a);
    double b3=max(1.0/Delta, max((double)(Delta+delta)/(Delta*n), xi>1e-12? delta*(xi+1)/(Delta*xi)-2 : -1e9));
    if(t<b1-1e-9){v1++; if(v1<=5) printf("VIOL1 %s t=%.9f b=%.9f\n",line.c_str(),t,b1);} 
    if(t<b2-1e-9){v2++; if(v2<=5) printf("VIOL2 %s t=%.9f b=%.9f\n",line.c_str(),t,b2);} 
    if(t<b3-1e-9){v3++; if(v3<=5) printf("VIOL3 %s t=%.9f b=%.9f\n",line.c_str(),t,b3);} 
    bool e1=fabs(t-b1)<1e-9, e2=fabs(t-b2)<1e-9; eq1+=e1; eq2+=e2;
    // characterisation: independent set I of size n-delta, every vertex of I adjacent to all of V\I, and a(G[V\I]) >= 2delta-n
    bool c=false; { unsigned I=0; // vertices of degree delta whose neighbourhood is the same set S of size delta and I = V\S independent
      for(int v=0;v<n&&!c;v++) if(__builtin_popcount(adj[v])==delta){ unsigned S=adj[v]; unsigned Iset=full&~S; if(__builtin_popcount(Iset)!=n-delta) continue; bool ok=true; for(int w=0;w<n;w++) if(Iset>>w&1){ if(adj[w]!=S) {ok=false;break;} } if(!ok) continue;
        // a(H) for H = G[S]
        vector<int> idx; for(int w=0;w<n;w++) if(S>>w&1) idx.push_back(w); int h=idx.size(); double aH;
        if(h==1) aH=1e9; else { Eigen::MatrixXd LH=Eigen::MatrixXd::Zero(h,h); for(int x=0;x<h;x++) for(int y=0;y<h;y++) if(x!=y && (adj[idx[x]]>>idx[y]&1)){ LH(x,y)=-1; LH(x,x)+=1; } Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> eh(LH,Eigen::EigenvaluesOnly); aH=eh.eigenvalues()[1]; }
        if(aH>=2*delta-n-1e-9) c=true; (void)I; } }
    ch+=c; bool e0=fabs(t-b0)<1e-9; eq0+=e0; if(t<b0-1e-9){v0++; printf("VIOL0 %s\n",line.c_str());} if(e0!=c){mm0++; if(mm0<=20) printf("MISMATCH0 %s eq=%d char=%d t=%.9f b0=%.9f\n",line.c_str(),e0,c,t,b0);}
    if(e1!=c){mm1++; if(mm1<=10) printf("MISMATCH1 %s eq=%d char=%d t=%.9f b1=%.9f\n",line.c_str(),e1,c,t,b1);} 
    if(e2!=c){mm2++; if(mm2<=10) printf("MISMATCH2 %s eq=%d char=%d t=%.9f b2=%.9f\n",line.c_str(),e2,c,t,b2);} 
  }
  printf("haemers: viol0=%lld eq0=%lld mismatch0=%lld\n",v0,eq0,mm0); printf("graphs=%lld viol1=%lld viol2=%lld viol3=%lld eq1=%lld eq2=%lld char=%lld mismatch1=%lld mismatch2=%lld\n",cnt,v1,v2,v3,eq1,eq2,ch,mm1,mm2);
}
