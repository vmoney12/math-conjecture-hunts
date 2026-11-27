// Cardoso–Jacobs–Trevisan question: for trees, is gamma(T) / m_T[0,1) bounded by a constant?
// Reads gentreeg -p parent arrays. m_T[0,1) via the Jacobs–Trevisan diagonalisation of L - I in exact rationals;
// domination number by tree DP. Prints, per n, the max ratio and a few examples.
#include <bits/stdc++.h>
using namespace std;
typedef __int128 L;
struct Q{L p,q;};
static L g(L a,L b){if(a<0)a=-a;if(b<0)b=-b;while(b){L t=a%b;a=b;b=t;}return a;}
static Q mk(L p,L q){if(q<0){p=-p;q=-q;} L d=g(p,q); if(d>1){p/=d;q/=d;} return {p,q};}
static Q sub(Q a,Q b){return mk(a.p*b.q-b.p*a.q,a.q*b.q);}
static Q inv(Q a){return mk(a.q,a.p);}
int main(int argc,char**argv){
  string line; long cnt=0; double best=0; vector<string> ex; long hist[64][64]={{0}};
  int nn=0;
  while(getline(cin,line)){
    if(line.empty()) continue;
    istringstream is(line); vector<int> par; int x; while(is>>x) par.push_back(x);
    int n=par.size(); nn=n; vector<vector<int>> ch(n+1); vector<int> deg(n+1,0);
    for(int i=1;i<=n;i++){ if(par[i-1]){ch[par[i-1]].push_back(i);deg[i]++;deg[par[i-1]]++;} }
    // Jacobs–Trevisan for L - I
    vector<Q> a(n+1); vector<char> cut(n+1,0);
    for(int v=n;v>=1;v--){
      a[v]=mk(deg[v]-1,1);
      int z=-1; for(int c:ch[v]) if(!cut[c] && a[c].p==0){z=c;break;}
      if(z>=0){ a[z]={2,1}; a[v]={-1,2}; cut[v]=1; }
      else for(int c:ch[v]) if(!cut[c]) a[v]=sub(a[v],inv(a[c]));
    }
    int neg=0; for(int v=1;v<=n;v++) if(a[v].p<0) neg++;
    // domination DP: in[v], dom[v] (not in, dominated by a child), und[v] (not in, not dominated yet)
    vector<int> in(n+1),dm(n+1),ud(n+1); const int INF=1e9;
    for(int v=n;v>=1;v--){
      int I=1,U=0; long D=0; int bestdiff=INF; bool any=false;
      for(int c:ch[v]){
        I+=min({in[c],dm[c],ud[c]});
        U+= (dm[c]>=INF?INF:dm[c]); if(U>INF)U=INF;
        int mc=min(in[c],dm[c]); D+=mc; bestdiff=min(bestdiff,in[c]-mc); any=true;
      }
      in[v]=I; ud[v]=U; dm[v]= any? (int)min<long>(INF,D+bestdiff) : INF;
    }
    int gam=min(in[1],dm[1]);
    cnt++; hist[gam][neg]++;
    double r=(double)gam/neg;
    if(r>best+1e-12){best=r;ex.clear();}
    if(fabs(r-best)<=1e-12 && ex.size()<5) ex.push_back(line);
  }
  printf("n=%d trees=%ld max gamma/m[0,1) = %.6f",nn,cnt,best);
  for(auto&e:ex) printf(" | %s",e.c_str()); printf("\n");
  for(int gm=0;gm<64;gm++)for(int m=0;m<64;m++) if(hist[gm][m] && (double)gm/m>1.0001) printf("  gamma=%d m=%d count=%ld\n",gm,m,hist[gm][m]);
}
