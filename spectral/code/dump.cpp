// read graph6, write binary records: header n; for each graph: invariants + spectra (double)
// record layout (doubles): [m, D, r, pi, rho, avgdist, girth, dmin, dmax, alpha, omega, nu(matching), gamma(domination), W(wiener), bip]
//  then A eig (n asc), L eig (n asc), Q eig (n asc), Dist eig (n asc), DL eig (n asc), DQ eig (n asc), normalized Laplacian eig (n asc)
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int n; unsigned adj[32];
bool parse(const string&s){
  n=s[0]-63; for(int i=0;i<n;i++)adj[i]=0;
  int bit=0,byte=0,idx=1;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(bit==0){byte=s[idx++]-63;bit=6;} bit--; if((byte>>bit)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;} }
  return true;
}
int alpha(unsigned mask, unsigned* g){
  if(!mask)return 0; int v=__builtin_ctz(mask);
  // pick vertex of max degree in mask
  int best=-1,bd=-1; for(unsigned m=mask;m;m&=m-1){int u=__builtin_ctz(m);int d=__builtin_popcount(g[u]&mask); if(d>bd){bd=d;best=u;}}
  if(bd<=0)return __builtin_popcount(mask);
  if(bd==1){ for(unsigned m=mask;m;m&=m-1){int u=__builtin_ctz(m); if(__builtin_popcount(g[u]&mask)==1) return 1+alpha(mask&~(1u<<u)&~g[u],g);} }
  return max(alpha(mask&~(1u<<best),g), 1+alpha(mask&~(1u<<best)&~g[best],g));
}
int matching(){ // dp over subsets: max matching
  int N=1<<n; static int dp[1<<16];
  dp[0]=0;
  for(int S=1;S<N;S++){ int v=__builtin_ctz(S); int R=S&~(1<<v); int best=dp[R];
    for(unsigned m=adj[v]&R;m;m&=m-1){int u=__builtin_ctz(m); best=max(best,1+dp[R&~(1<<u)]);}
    dp[S]=best;}
  return dp[N-1];
}
int domination(){
  unsigned all=(1u<<n)-1;
  for(int k=1;k<=n;k++){
    // iterate subsets of size k
    unsigned S=(1u<<k)-1;
    while(S<=all){ unsigned cov=S; for(unsigned m=S;m;m&=m-1)cov|=adj[__builtin_ctz(m)]; if(cov==all)return k;
      unsigned c=S&-S, r=S+c; S=(((r^S)>>2)/c)|r; if(S==0)break; }
  }
  return n;
}
int main(){
  string s; vector<double> rec;
  Eigen::MatrixXd M;
  int dist[32][32];
  FILE*out=stdout;
  while(getline(cin,s)){
    parse(s);
    // distances
    for(int a=0;a<n;a++){ for(int b=0;b<n;b++)dist[a][b]=-1; dist[a][a]=0; unsigned fr=1u<<a,seen=fr; int d=0;
      while(fr){unsigned nx=0; for(unsigned f=fr;f;f&=f-1)nx|=adj[__builtin_ctz(f)]; nx&=~seen; d++; for(unsigned f=nx;f;f&=f-1)dist[a][__builtin_ctz(f)]=d; seen|=nx; fr=nx;} }
    int m=0,D=0,r=1000,dmin=100,dmax=0; double W=0; vector<double> tr(n,0),deg(n);
    for(int a=0;a<n;a++){deg[a]=__builtin_popcount(adj[a]); m+=deg[a]; dmin=min(dmin,(int)deg[a]); dmax=max(dmax,(int)deg[a]); int ecc=0; for(int b=0;b<n;b++){ecc=max(ecc,dist[a][b]); tr[a]+=dist[a][b];} D=max(D,ecc); r=min(r,ecc); W+=tr[a];}
    m/=2; W/=2;
    double pi=*min_element(tr.begin(),tr.end())/(n-1), rho=*max_element(tr.begin(),tr.end())/(n-1), avgd=W/(n*(n-1)/2.0);
    // girth
    int girth=1000; for(int a=0;a<n;a++){ // BFS from a for shortest cycle
      vector<int> dd(n,-1),par(n,-1); dd[a]=0; deque<int>Qd{a};
      while(!Qd.empty()){int u=Qd.front();Qd.pop_front(); for(unsigned f=adj[u];f;f&=f-1){int w=__builtin_ctz(f); if(dd[w]<0){dd[w]=dd[u]+1;par[w]=u;Qd.push_back(w);} else if(par[u]!=w) girth=min(girth,dd[u]+dd[w]+1);}} }
    if(girth==1000)girth=0;
    unsigned comp[32]; for(int a=0;a<n;a++)comp[a]=((1u<<n)-1)&~adj[a]&~(1u<<a);
    int al=alpha((1u<<n)-1,adj), om=alpha((1u<<n)-1,comp);
    int nu=matching(), ga=domination();
    // bipartite check
    int bip=1; { vector<int>col(n,-1); for(int a=0;a<n&&bip;a++)if(col[a]<0){col[a]=0;deque<int>Qd{a};while(!Qd.empty()&&bip){int u=Qd.front();Qd.pop_front();for(unsigned f=adj[u];f;f&=f-1){int w=__builtin_ctz(f); if(col[w]<0){col[w]=1-col[u];Qd.push_back(w);} else if(col[w]==col[u])bip=0;}}} }
    double inv[15]={(double)m,(double)D,(double)r,pi,rho,avgd,(double)girth,(double)dmin,(double)dmax,(double)al,(double)om,(double)nu,(double)ga,W,(double)bip};
    fwrite(inv,8,15,out);
    M.resize(n,n);
    auto eig=[&](){Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(M,Eigen::EigenvaluesOnly); fwrite(es.eigenvalues().data(),8,n,out);};
    for(int a=0;a<n;a++)for(int b=0;b<n;b++)M(a,b)=(adj[a]>>b)&1; eig();
    for(int a=0;a<n;a++)for(int b=0;b<n;b++)M(a,b)=(a==b)?deg[a]:-(double)((adj[a]>>b)&1); eig();
    for(int a=0;a<n;a++)for(int b=0;b<n;b++)M(a,b)=(a==b)?deg[a]:(double)((adj[a]>>b)&1); eig();
    for(int a=0;a<n;a++)for(int b=0;b<n;b++)M(a,b)=dist[a][b]; eig();
    for(int a=0;a<n;a++)for(int b=0;b<n;b++)M(a,b)=(a==b)?tr[a]:-dist[a][b]; eig();
    for(int a=0;a<n;a++)for(int b=0;b<n;b++)M(a,b)=(a==b)?tr[a]:dist[a][b]; eig();
    for(int a=0;a<n;a++)for(int b=0;b<n;b++)M(a,b)=(a==b)?1.0:-(double)((adj[a]>>b)&1)/sqrt(deg[a]*deg[b]); eig();
  }
}
