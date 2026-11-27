/* Wiener polynomials of trees: W(T;x)=sum_{pairs} x^{d(u,v)}, reduced What=W/x.
   Per run: top trees by largest imaginary part of a Wiener root (Wang Conj 6.1),
   top trees by largest modulus (Remark 6.2), and trees with a repeated root other than -1
   (Wang Problem 8), screened by gcd(R,R') mod two primes after removing factors (x+1). */
#include <stdio.h>
#include <string.h>
#include <math.h>
#include <complex.h>
#define MAXN 64
typedef long long ll;
static int n; static int adjl[MAXN][MAXN], deg[MAXN];
static int parse_s6(const char*s){
  if(s[0]!=':') return -1; int i=1; n=s[i++]-63; if(n>62||n<1) return -1;
  int k=0; while((1<<k)<n) k++;
  memset(deg,0,sizeof deg);
  int v=0; int cur=0, bits=0; int ne=0;
  for(;;){
    /* read 1 bit */
    if(bits==0){ if(!s[i]||s[i]=='\n') break; cur=s[i++]-63; bits=6; }
    bits--; int b=(cur>>bits)&1;
    int x=0, ok=1;
    for(int j=0;j<k;j++){ if(bits==0){ if(!s[i]||s[i]=='\n'){ok=0;break;} cur=s[i++]-63; bits=6; } bits--; x=(x<<1)|((cur>>bits)&1); }
    if(!ok) break;
    if(b) v++;
    if(v>=n) break;
    if(x>v) v=x; else { if(x>=n) break; adjl[x][deg[x]++]=v; adjl[v][deg[v]++]=x; ne++; }
  }
  return ne;
}

static int aberth(double *c, int m, double complex *z){
  double R=0; for(int i=0;i<m;i++){ double t=pow(fabs(c[i]),1.0/(m-i)); if(t>R) R=t; } if(R==0) R=1;
  for(int i=0;i<m;i++) z[i]=R*cexp(I*(2*M_PI*i/m+0.4));
  for(int it=0;it<300;it++){ double mx=0;
    for(int i=0;i<m;i++){ double complex p=c[m], dp=0;
      for(int j=m-1;j>=0;j--){ dp=dp*z[i]+p; p=p*z[i]+c[j]; }
      double complex r=p/dp, s=0; for(int j=0;j<m;j++) if(j!=i) s+=1.0/(z[i]-z[j]);
      double complex w=r/(1.0-r*s); z[i]-=w; double a=cabs(w)/(cabs(z[i])+1e-300); if(a>mx) mx=a; }
    if(mx<1e-13) return 1; if(it>60 && mx<1e-9) return 2; }
  return 0; }
static ll pw(ll a,ll e,ll p){ ll r=1; a%=p; if(a<0)a+=p; while(e){ if(e&1) r=(__int128)r*a%p; a=(__int128)a*a%p; e>>=1;} return r; }
static int gcddeg(const ll*c,int d,ll p){ /* degree of gcd(f,f') mod p, f low->high */
  ll a[MAXN+1],b[MAXN+1]; int da=d, db=d-1;
  for(int i=0;i<=d;i++){ a[i]=c[i]%p; if(a[i]<0)a[i]+=p; }
  for(int i=0;i<d;i++){ b[i]=(ll)((__int128)c[i+1]*(i+1)%p); if(b[i]<0)b[i]+=p; }
  while(db>=0 && b[db]==0) db--; if(db<0) return da;
  while(db>=0){ /* a mod b */
    while(da>=db && da>=0){ if(a[da]==0){da--; continue;} ll f=(__int128)a[da]*pw(b[db],p-2,p)%p;
      for(int i=0;i<=db;i++){ a[da-db+i]=(a[da-db+i]-(__int128)f*b[i])%p; if(a[da-db+i]<0)a[da-db+i]+=p; } da--; }
    while(da>=0 && a[da]==0) da--;
    ll t[MAXN+1]; memcpy(t,a,sizeof t); int dt=da; memcpy(a,b,sizeof a); da=db; memcpy(b,t,sizeof b); db=dt; }
  return da; }
#define TOP 4
static double imv[TOP]; static char ims[TOP][256]; static double mdv[TOP]; static char mds[TOP][256];
static void ins(double *v, char s[][256], double x, const char*l){ for(int i=0;i<TOP;i++) if(x>v[i]+1e-12){ for(int j=TOP-1;j>i;j--){ v[j]=v[j-1]; strcpy(s[j],s[j-1]); } v[i]=x; strncpy(s[i],l,255); return; } }
int main(){ char line[4096]; ll cnt=0, nc0=0, rep=0, minus1sq=0;
  for(int i=0;i<TOP;i++){ imv[i]=-1; mdv[i]=-1; }
  while(fgets(line,sizeof line,stdin)){ int Ls=strlen(line); while(Ls&&(line[Ls-1]=='\n'||line[Ls-1]=='\r')) line[--Ls]=0; if(!Ls) continue;
    if(parse_s6(line)!=n-1) continue; cnt++;
    ll W[MAXN+1]={0}; int D=0;
    for(int s=0;s<n;s++){ int dist[MAXN], q[MAXN], h=0,t=0; for(int i=0;i<n;i++) dist[i]=-1; dist[s]=0; q[t++]=s;
      while(h<t){ int v=q[h++]; for(int j=0;j<deg[v];j++){ int u=adjl[v][j]; if(dist[u]<0){ dist[u]=dist[v]+1; q[t++]=u; } } }
      for(int i=s+1;i<n;i++){ W[dist[i]]++; if(dist[i]>D) D=dist[i]; } }
    int m=D-1; if(m<1) continue;   /* What = sum W[i] x^{i-1}, degree D-1 */
    ll R[MAXN+1]; for(int i=0;i<=m;i++) R[i]=W[i+1];
    /* repeated roots other than -1: strip (x+1) factors exactly */
    ll C[MAXN+1]; memcpy(C,R,sizeof C); int dc=m, k1=0;
    for(;;){ ll v=0; for(int i=dc;i>=0;i--) v=-v+C[i]; if(v!=0||dc==0) break;
      ll Q[MAXN+1]; Q[dc-1]=C[dc]; for(int i=dc-1;i>=1;i--) Q[i-1]=C[i]-Q[i]; memcpy(C,Q,sizeof Q); dc--; k1++; }
    if(k1>=2) minus1sq++;
    if(dc>=2 && gcddeg(C,dc,1000000007LL)>0 && gcddeg(C,dc,998244353LL)>0){ rep++; printf("REPEAT %s k1=%d W",line,k1); for(int i=1;i<=D;i++) printf(" %lld",W[i]); printf("\n"); fflush(stdout); }
    double c[MAXN+1]; for(int i=0;i<=m;i++) c[i]=(double)R[i]/R[m];
    double complex z[MAXN]; int ok=aberth(c,m,z); if(ok==0) nc0++;
    double mi=0, mm=0; for(int i=0;i<m;i++){ if(cimag(z[i])>mi) mi=cimag(z[i]); if(cabs(z[i])>mm) mm=cabs(z[i]); }
    ins(imv,ims,mi,line); ins(mdv,mds,mm,line); }
  printf("count %lld failed %lld repeated_non_minus1 %lld minus1_double %lld\n",cnt,nc0,rep,minus1sq);
  for(int i=0;i<TOP;i++) printf("IM %.12f %s\n",imv[i],ims[i]);
  for(int i=0;i<TOP;i++) printf("MOD %.12f %s\n",mdv[i],mds[i]);
  return 0; }
