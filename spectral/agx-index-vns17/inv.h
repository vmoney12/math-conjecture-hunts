#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
struct Inv{int n,m,diam,rad,girth,gamma,alpha,nu,chi,omega,delta,Delta; double lam1,lam2,lamn,avgd,q1,mu1,a; bool conn;};
static int n_; static unsigned adjm[32];
static bool parse_g6(const char*s){int p=0;n_=s[p++]-63;for(int i=0;i<n_;i++)adjm[i]=0;int bit=6,cur=0;
 for(int j=1;j<n_;j++)for(int i=0;i<j;i++){if(bit==6){cur=s[p++]-63;bit=0;}int b=(cur>>(5-bit))&1;bit++;if(b){adjm[i]|=1u<<j;adjm[j]|=1u<<i;}}return true;}
static Inv compute(){Inv r; int n=n_; r.n=n; r.m=0; r.delta=99;r.Delta=0;
 for(int i=0;i<n;i++){int d=__builtin_popcount(adjm[i]); r.m+=d; r.delta=min(r.delta,d); r.Delta=max(r.Delta,d);} r.m/=2;
 // distances
 int D[32][32]; r.conn=true; long tot=0; r.diam=0; r.rad=99;
 for(int s=0;s<n;s++){for(int t=0;t<n;t++)D[s][t]=-1; D[s][s]=0; unsigned fr=1u<<s, seen=fr; int k=0; while(fr){k++; unsigned nf=0; for(int u=0;u<n;u++) if(fr>>u&1) nf|=adjm[u]; nf&=~seen; for(int u=0;u<n;u++) if(nf>>u&1) D[s][u]=k; seen|=nf; fr=nf;}
  int e=0; for(int t=0;t<n;t++){ if(D[s][t]<0){r.conn=false;} else {e=max(e,D[s][t]); tot+=D[s][t];}} r.diam=max(r.diam,e); r.rad=min(r.rad,e);}
 r.avgd = n>1 ? (double)tot/(n*(n-1.0)) : 0;
 // girth
 r.girth=1000; for(int s=0;s<n;s++){ int dist[32],par[32]; for(int i=0;i<n;i++)dist[i]=-1; dist[s]=0; par[s]=-1; int q[32],h=0,t=0; q[t++]=s; while(h<t){int u=q[h++]; for(int v=0;v<n;v++) if(adjm[u]>>v&1){ if(dist[v]<0){dist[v]=dist[u]+1;par[v]=u;q[t++]=v;} else if(par[u]!=v) r.girth=min(r.girth,dist[u]+dist[v]+1);} } }
 // independence, clique via bitmask search
 unsigned full=(n==32)?~0u:((1u<<n)-1);
 function<int(unsigned)> mis=[&](unsigned P)->int{ if(!P) return 0; int v=__builtin_ctz(P); // branch on vertex of max degree in P
   int best=v,bd=-1; for(unsigned Q=P;Q;Q&=Q-1){int u=__builtin_ctz(Q); int d=__builtin_popcount(adjm[u]&P); if(d>bd){bd=d;best=u;}}
   if(bd<=0) return __builtin_popcount(P);
   int a=mis(P&~(1u<<best)); int b=1+mis(P&~(1u<<best)&~adjm[best]); return max(a,b);};
 r.alpha=mis(full);
 unsigned cadj[32]; for(int i=0;i<n;i++) cadj[i]=(~adjm[i])&full&~(1u<<i);
 { unsigned save[32]; memcpy(save,adjm,sizeof(save)); memcpy(adjm,cadj,sizeof(cadj)); r.omega=mis(full); memcpy(adjm,save,sizeof(save)); }
 // domination number: smallest k with a dominating set (brute force by size)
 { r.gamma=n; unsigned cl[32]; for(int i=0;i<n;i++) cl[i]=adjm[i]|(1u<<i);
   for(int k=1;k<=n && r.gamma==n;k++){ // enumerate subsets of size k
     vector<int> idx(k); for(int i=0;i<k;i++)idx[i]=i;
     while(true){ unsigned cov=0; for(int i=0;i<k;i++) cov|=cl[idx[i]]; if(cov==full){r.gamma=k;break;}
       int i=k-1; while(i>=0 && idx[i]==n-k+i) i--; if(i<0)break; idx[i]++; for(int j=i+1;j<k;j++) idx[j]=idx[j-1]+1; } } }
 // matching number via bitmask DP
 { vector<signed char> dp(1u<<n,-1); function<int(unsigned)> mm=[&](unsigned S)->int{ if(!S) return 0; if(dp[S]>=0) return dp[S]; int v=__builtin_ctz(S); unsigned S2=S&~(1u<<v); int best=mm(S2); for(unsigned Q=adjm[v]&S2;Q;Q&=Q-1){int u=__builtin_ctz(Q); best=max(best,1+mm(S2&~(1u<<u)));} return dp[S]=best;}; r.nu=mm(full); }
 // chromatic number: smallest k with partition into k independent sets (DP over subsets)
 { vector<char> ind(1u<<n,0); ind[0]=1; for(unsigned S=1;S<=full;S++){int v=__builtin_ctz(S); unsigned R=S&~(1u<<v); ind[S]= ind[R] && !(adjm[v]&R);} 
   vector<signed char> f(1u<<n,0); for(unsigned S=1;S<=full;S++){ int best=99; for(unsigned T=S;T;T=(T-1)&S){ if((T & (S&-S)) && ind[T]) best=min(best,1+f[S&~T]); } f[S]=best; } r.chi=f[full]; }
 // spectra
 Eigen::MatrixXd A=Eigen::MatrixXd::Zero(n,n), L=A, Q=A; for(int i=0;i<n;i++){int d=__builtin_popcount(adjm[i]); L(i,i)=d;Q(i,i)=d; for(int j=0;j<n;j++) if(adjm[i]>>j&1){A(i,j)=1;L(i,j)=-1;Q(i,j)=1;}}
 Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(A,Eigen::EigenvaluesOnly); r.lam1=es.eigenvalues()(n-1); r.lam2=n>1?es.eigenvalues()(n-2):0; r.lamn=es.eigenvalues()(0);
 Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> el(L,Eigen::EigenvaluesOnly); r.mu1=el.eigenvalues()(n-1); r.a=n>1?el.eigenvalues()(1):0;
 Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> eq(Q,Eigen::EigenvaluesOnly); r.q1=eq.eigenvalues()(n-1);
 return r;}
