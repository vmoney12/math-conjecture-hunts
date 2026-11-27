// Wang–Qiu–Qian–Wang (EJC 27(4) 2020 #P4.55) Conjecture 8 test, pass over all mixed graphs (= digraphs, 2-cycles = undirected edges).
// H_uv = 1 (edge), i (u->v), -i (v->u). W = [e, He, ..., H^{n-1}e]. Generalized cospectral graphs have equal |det W|
// (their walk Gram matrices W*W agree), so only graphs with |det W| = d*2^floor(n/2), d odd square-free, can be candidates
// or mates of candidates. For those we print: digraph6, d, Re det, Im det, charpoly(H), charpoly(J-I-H).
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
typedef long long ll;
struct G{ll r,i;};
static inline G mul(G a,G b){return {a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r};}
static inline G add(G a,G b){return {a.r+b.r,a.i+b.i};}
static bool sqfree_odd(ll d){ if(d<=0||d%2==0) return false; for(ll p=3;p*p<=d;p+=2){ if(d%p==0){ d/=p; if(d%p==0) return false; } } return true; }
// exact charpoly by Faddeev-LeVerrier over Gaussian integers; returns integer coefficients c_0..c_{n-1} (monic, x^n omitted)
static vector<ll> charpoly(const vector<vector<G>>&A,int n){
  vector<vector<G>> M(n,vector<G>(n,{0,0})), T(n,vector<G>(n));
  vector<ll> c(n+1,0); c[n]=1;
  for(int k=1;k<=n;k++){
    // M = A*M + c_{n-k+1} I
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){G s={0,0}; for(int t=0;t<n;t++) s=add(s,mul(A[i][t],M[t][j])); T[i][j]=s;}
    for(int i=0;i<n;i++)for(int j=0;j<n;j++) M[i][j]=T[i][j];
    for(int i=0;i<n;i++) M[i][i].r+=c[n-k+1];
    // c_{n-k} = -tr(A M)/k
    G tr={0,0}; for(int i=0;i<n;i++)for(int t=0;t<n;t++) tr=add(tr,mul(A[i][t],M[t][i]));
    if(tr.i!=0||tr.r%k!=0){fprintf(stderr,"charpoly error\n"); exit(1);}
    c[n-k]=-tr.r/k;
  }
  c.pop_back(); return c;
}
int main(int argc,char**argv){
  string s; long cnt=0,pass=0,big=0;
  while(getline(cin,s)){
    if(s.empty()||s[0]!='&') continue;
    int n=s[1]-63; const char*p=s.c_str()+2;
    vector<vector<int>> a(n,vector<int>(n,0));
    for(int k=0;k<n*n;k++){int byte=k/6,b=5-(k%6); a[k/n][k%n]=((p[byte]-63)>>b)&1;}
    vector<vector<G>> H(n,vector<G>(n,{0,0}));
    for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){
      if(a[u][v]&&a[v][u]){H[u][v]={1,0};H[v][u]={1,0};}
      else if(a[u][v]){H[u][v]={0,1};H[v][u]={0,-1};}
      else if(a[v][u]){H[u][v]={0,-1};H[v][u]={0,1};}
    }
    cnt++;
    // W
    Eigen::MatrixXcd W(n,n); vector<G> x(n,{1,0});
    for(int k=0;k<n;k++){
      for(int i=0;i<n;i++) W(i,k)=complex<double>((double)x[i].r,(double)x[i].i);
      vector<G> y(n,{0,0}); for(int i=0;i<n;i++)for(int t=0;t<n;t++) y[i]=add(y[i],mul(H[i][t],x[t])); x=y;
    }
    complex<double> dw=W.partialPivLu().determinant();
    double ab=abs(dw); if(ab<0.5) continue;
    if(ab>1e13){big++; continue;}
    ll xr=llround(dw.real()), yr=llround(dw.imag());
    if(fabs(dw.real()-xr)>1e-3||fabs(dw.imag()-yr)>1e-3){big++; continue;}
    __int128 N=(__int128)xr*xr+(__int128)yr*yr;
    ll sq=llround(sqrtl((long double)N)); while((__int128)sq*sq>N) sq--; while((__int128)(sq+1)*(sq+1)<=N) sq++;
    if((__int128)sq*sq!=N) continue;
    ll pw=1LL<<(n/2); if(sq%pw) continue; ll d=sq/pw; if(!sqfree_odd(d)) continue;
    pass++;
    vector<vector<G>> K(n,vector<G>(n));
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){ K[i][j]= (i==j)? G{0,0} : G{1-H[i][j].r, -H[i][j].i}; }
    auto c1=charpoly(H,n), c2=charpoly(K,n);
    printf("%s %lld %lld %lld",s.c_str(),d,xr,yr);
    printf(" H"); for(ll v:c1) printf(":%lld",v);
    printf(" K"); for(ll v:c2) printf(":%lld",v);
    printf("\n");
  }
  fprintf(stderr,"graphs=%ld passed=%ld big_or_inexact=%ld\n",cnt,pass,big);
}
