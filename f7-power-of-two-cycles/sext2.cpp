// Build sextet graph S(p) (component of a Klein-four subgroup), conjugation action of u=[[1,1],[0,1]],
// enumerate cycles of length LMIN..LMAX through orbit representatives under <u>.
// usage: sext p LMIN LMAX out_prefix
#include <bits/stdc++.h>
using namespace std;
typedef long long ll; typedef array<ll,4> M;
ll p;
M norm(M m){ for(auto&x:m){x%=p; if(x<0)x+=p;} ll f=m[0]?m[0]:m[1]; if(f>(p-1)/2) for(auto&x:m) x=(p-x)%p; return m;}
M mul(const M&x,const M&y){ return M{(x[0]*y[0]+x[1]*y[2])%p,(x[0]*y[1]+x[1]*y[3])%p,(x[2]*y[0]+x[3]*y[2])%p,(x[2]*y[1]+x[3]*y[3])%p};}
ll code(const M&m){ return ((m[0]*p+m[1])*p+m[2])*p+m[3];}
M dec(ll c){ M m; m[3]=c%p;c/=p; m[2]=c%p;c/=p; m[1]=c%p;c/=p; m[0]=c; return m;}
typedef array<ll,3> K;
struct KH{ size_t operator()(const K&k)const{ return k[0]*1000003ULL ^ k[1]*998244353ULL ^ k[2]*7919ULL;}};
K key(M a,M b,M c){ K k{code(norm(a)),code(norm(b)),code(norm(c))}; sort(k.begin(),k.end()); return k;}
ll is2;
K nbr(const K&V,int i){ M z=dec(V[i]), u=dec(V[(i+1)%3]); M X={(1+z[0])*is2%p, z[1]*is2%p, z[2]*is2%p,(1+z[3])*is2%p};
  M X3=mul(mul(X,X),X); return key(z,mul(u,X),mul(u,X3)); }
int main(int argc,char**argv){
  p=atoll(argv[1]); int LMIN=atoi(argv[2]), LMAX=atoi(argv[3]); string pre=argv[4];
  ll s2=-1; for(ll s=0;s<p;s++) if(s*s%p==2){s2=s;break;} 
  auto pw=[&](ll b,ll e){ll r=1;b%=p;while(e){if(e&1)r=r*b%p;b=b*b%p;e>>=1;}return r;};
  is2=pw(s2,p-2);
  M A={0,1,p-1,0}; ll x0=-1,y0=-1; for(ll x=0;x<p&&x0<0;x++) for(ll y=0;y<p;y++) if((x*x+y*y+1)%p==0){x0=x;y0=y;break;}
  M B={x0,y0,y0,(p-x0)%p}; M C=mul(A,B);
  K V0=key(A,B,C);
  unordered_map<K,int,KH> id; vector<K> vs; id[V0]=0; vs.push_back(V0);
  vector<array<int,3>> adj;
  for(size_t h=0;h<vs.size();h++){ array<int,3> a; for(int i=0;i<3;i++){ K w=nbr(vs[h],i); auto it=id.find(w); int j; if(it==id.end()){ j=vs.size(); id[w]=j; vs.push_back(w);} else j=it->second; a[i]=j;} adj.push_back(a);}
  int n=vs.size(); fprintf(stderr,"n=%d\n",n);
  // conjugation by u: V -> u^-1 V u
  M U={1,1,0,1}, Ui={1,p-1,0,1};
  vector<int> perm(n); vector<array<int,3>> emap(n);
  for(int v=0;v<n;v++){ K W; M c[3]; for(int i=0;i<3;i++) c[i]=norm(mul(mul(Ui,dec(vs[v][i])),U)); W=key(c[0],c[1],c[2]); auto it=id.find(W); if(it==id.end()){fprintf(stderr,"u not preserving component\n"); return 1;} perm[v]=it->second; for(int i=0;i<3;i++){ ll cc=code(c[i]); int j=find(W.begin(),W.end(),cc)-W.begin(); emap[v][i]=j; } }
  // check equivariance
  for(int v=0;v<n;v++) for(int i=0;i<3;i++) if(perm[adj[v][i]]!=adj[perm[v]][emap[v][i]]){fprintf(stderr,"equivariance fail\n");return 1;}
  // orbits
  vector<int> orb(n,-1), ofs(n,0); vector<int> reps; 
  for(int v=0;v<n;v++) if(orb[v]<0){ int r=reps.size(); reps.push_back(v); int w=v,k=0; while(orb[w]<0){orb[w]=r; ofs[w]=k++; w=perm[w];} }
  fprintf(stderr,"orbits %zu\n",reps.size());
  // write graph
  { FILE*f=fopen((pre+".adj").c_str(),"w"); fprintf(f,"%d\n",n); for(int v=0;v<n;v++) fprintf(f,"%d %d %d\n",adj[v][0],adj[v][1],adj[v][2]); fclose(f);}
  { FILE*f=fopen((pre+".act").c_str(),"w"); for(int v=0;v<n;v++) fprintf(f,"%d %d %d %d %d %d\n",perm[v],emap[v][0],emap[v][1],emap[v][2],orb[v],ofs[v]); fclose(f);}
  // cycles through reps
  int H=(LMAX+1)/2;
  // transport: tr[v][i] = edge index at v corresponding to rep edge i
  vector<array<int,3>> tr(n); vector<char> done(n,0);
  for(int r: reps){ tr[r]={0,1,2}; done[r]=1; int w=r; while(!done[perm[w]]){ int x=perm[w]; for(int i=0;i<3;i++) tr[x][i]=emap[w][tr[w][i]]; done[x]=1; w=x; } }
  set<vector<int>> cons; long tot=0; vector<long> cnt(LMAX+1,0);
  size_t MR = argc>5? atoi(argv[5]) : reps.size(); for(size_t ri=0; ri<min(MR,reps.size()); ri++){ int R=reps[ri];
    // enumerate nonbacktracking paths length 1..H: store as arrays
    vector<vector<int>> paths[64]; // by length
    vector<vector<int>> cur; for(int i=0;i<3;i++) cur.push_back({R,adj[R][i]});
    vector<vector<vector<int>>> byLen(H+1); byLen[1]=cur;
    for(int l=2;l<=H;l++){ vector<vector<int>> nx; for(auto&pth:byLen[l-1]){ int u=pth.back(), pr=pth[pth.size()-2]; for(int i=0;i<3;i++){int w=adj[u][i]; if(w==pr) continue; auto q=pth; q.push_back(w); nx.push_back(q);} } byLen[l]=nx; }
    for(int L=LMIN;L<=LMAX;L++){ int l1=L/2,l2=L-l1; unordered_map<int,vector<int>> e2; for(int k=0;k<(int)byLen[l2].size();k++) e2[byLen[l2][k].back()].push_back(k);
      for(auto&a:byLen[l1]){ auto it=e2.find(a.back()); if(it==e2.end()) continue; for(int k:it->second){ auto&b=byLen[l2][k]; if(a[1]==b[1]) continue; if(l1==l2){ if(a[1]>b[1]) continue;} else { if(a[1]>b[1]) continue; }
          // check internal disjointness
          unordered_set<int> S(a.begin()+1,a.end()-1); bool ok=true; for(size_t t=1;t+1<b.size();t++) if(S.count(b[t])){ok=false;break;} if(!ok) continue;
          vector<int> cyc(a.begin(),a.end()); for(int t=(int)b.size()-2;t>=1;t--) cyc.push_back(b[t]);
          vector<int> lit; lit.push_back(L); vector<int> body; int Lc=cyc.size();
          for(int t=0;t<Lc;t++){ int v=cyc[t], a1=cyc[(t+Lc-1)%Lc], a2=cyc[(t+1)%Lc]; int e=-1; for(int i=0;i<3;i++) if(adj[v][i]!=a1&&adj[v][i]!=a2) e=i; int ri=-1; for(int i=0;i<3;i++) if(tr[v][i]==e) ri=i; body.push_back(orb[v]*3+ri);} sort(body.begin(),body.end()); lit.insert(lit.end(),body.begin(),body.end()); cons.insert(lit); cnt[L]++; tot++; } } }
  }
  FILE*fc=fopen((pre+".cons").c_str(),"w"); for(auto&c:cons){ for(size_t t=0;t<c.size();t++) fprintf(fc,t?" %d":"%d",c[t]); fprintf(fc,"\n"); } fclose(fc); fprintf(stderr,"distinct constraints %zu\n",cons.size());
  for(int L=LMIN;L<=LMAX;L++) fprintf(stderr,"L=%d cycles through reps %ld\n",L,cnt[L]);
}
