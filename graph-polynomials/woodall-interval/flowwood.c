/* flowpoly: full flow polynomial; counts real roots in (2,tau^2). Derived from flowgold: Flow polynomial of a graph evaluated exactly at q1 = 3 - phi and q2 = 2 - phi, in Z[phi] (phi^2 = phi + 1).
   F(G,q) = sum_{A subset E} (-1)^{|E|-|A|} q^{nullity(A)}. Frontier (connectivity partition) transfer method.
   Input graph6 lines; output: g6 E a1 b1 a2 b2  meaning F(q1)=a1+b1*phi, F(q2)=a2+b2*phi.
   With argument "poly": instead evaluates at integer q = 0..K and prints values (for checking). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef long long ll; typedef uint64_t u64;
#define MAXN 32
#define NL 17
static int n; static unsigned adjm[MAXN]; static int nb[MAXN][MAXN], dg[MAXN];
static int parse(const char*s){int i=0; n=s[i++]-63; if(n>30) return -1; memset(adjm,0,sizeof adjm); memset(dg,0,sizeof dg); int bit=0,c=0;
 for(int j=1;j<n;j++) for(int a=0;a<j;a++){ if(bit==0){c=s[i++]-63;bit=6;} bit--; if((c>>bit)&1){adjm[a]|=1u<<j;adjm[j]|=1u<<a; nb[a][dg[a]++]=j; nb[j][dg[j]++]=a;} } return 0;}
/* lane arithmetic: values in Z[phi] for two points, or integers */
static int mode_int=0; static ll qint[NL];
typedef struct { ll v[NL]; } val;
static inline val vneg(val x){ for(int i=0;i<NL;i++) x.v[i]=-x.v[i]; return x; }
static inline val vadd(val x,val y){ for(int i=0;i<NL;i++) x.v[i]+=y.v[i]; return x; }
static inline val vmulq(val x){ val r; r.v[0]=0; for(int i=1;i<NL;i++) r.v[i]=x.v[i-1]; return r; }
/* states */
#define HS (1<<16)
static u64 key[2][HS]; static val sval[2][HS]; static int used[2][HS]; static int ns[2]; static int list[2][HS];
static int cur;
static void clear(int t){ for(int i=0;i<ns[t];i++) used[t][list[t][i]]=0; ns[t]=0; }
static void put(int t,u64 k,val v){ u64 h=(k*0x9E3779B97F4A7C15ULL)>>48; while(used[t][h] && key[t][h]!=k) h=(h+1)&(HS-1);
  if(!used[t][h]){ used[t][h]=1; key[t][h]=k; sval[t][h]=v; list[t][ns[t]++]=h; if(ns[t]>HS/2){fprintf(stderr,"too many states\n"); exit(1);} } else sval[t][h]=vadd(sval[t][h],v); }
static int fr[MAXN], nf; /* frontier vertex ids by position */
static inline int lab(u64 k,int p){ return (k>>(4*p))&15; }
static u64 canon(int *l,int m){ int map[16]; for(int i=0;i<16;i++) map[i]=-1; int nx=0; u64 k=0; for(int p=0;p<m;p++){ if(map[l[p]]<0) map[l[p]]=nx++; k|=(u64)map[l[p]]<<(4*p); } return k; }

#include <math.h>
#include <complex.h>
static int aberth(double *c, int m, double complex *z){
  double R=0; for(int i=0;i<m;i++){ double t=pow(fabs(c[i]),1.0/(m-i)); if(t>R) R=t; } if(R==0) R=1;
  for(int i=0;i<m;i++) z[i]=R*cexp(I*(2*M_PI*i/m+0.4));
  for(int it=0;it<500;it++){ double mx=0;
    for(int i=0;i<m;i++){ double complex p=c[m], dp=0;
      for(int j=m-1;j>=0;j--){ dp=dp*z[i]+p; p=p*z[i]+c[j]; }
      double complex r=p/dp, s=0; for(int j=0;j<m;j++) if(j!=i) s+=1.0/(z[i]-z[j]);
      double complex w=r/(1.0-r*s); z[i]-=w; double a=cabs(w)/(cabs(z[i])+1e-300); if(a>mx) mx=a; }
    if(mx<1e-14) return 1; if(it>80 && mx<1e-10) return 2; }
  return 0; }

#ifndef AN
#define AN 8
#define BN 9
#define DEN 3
#endif
static __int128 PA[NL][NL], PB[NL][NL]; static int pinit=0; static long long withV1=0,withV2=0;
static void pinit_f(void){ memset(PA,0,sizeof PA); memset(PB,0,sizeof PB); PA[0][0]=1; PB[0][0]=1;
  for(int i=1;i<NL;i++){ for(int j=0;j<=i;j++){ __int128 a=0,b=0; if(j<i){ a+=AN*PA[i-1][j]; b+=DEN*PB[i-1][j]; } if(j>0){ a+=BN*PA[i-1][j-1]; b+=DEN*PB[i-1][j-1]; } PA[i][j]=a; PB[i][j]=b; } } pinit=1; }
/* sign variations of (8(1+x))^d p((16+21x)/(8(1+x))): upper bound for #roots of p in (2, 21/8), same parity */
static int descartes(const ll*c,int d){ if(!pinit) pinit_f(); __int128 Q[NL]; for(int j=0;j<=d;j++) Q[j]=0;
  for(int i=0;i<=d;i++){ if(!c[i]) continue; for(int a=0;a<=i;a++) for(int b=0;b<=d-i;b++) Q[a+b]+=(__int128)c[i]*PA[i][a]*PB[d-i][b]; }
  int V=0, sg=0; for(int j=0;j<=d;j++){ if(Q[j]==0) continue; int t=Q[j]>0?1:-1; if(sg && t!=sg) V++; sg=t; } return V; }

/* cyclic edge-connectivity of the current graph, capped at 4 (brute force over edge subsets of size <= 3) */
static int cycec(void){ int eu[64],ev[64],m=0; for(int a=0;a<n;a++) for(int b=a+1;b<n;b++) if(adjm[a]>>b&1){eu[m]=a;ev[m]=b;m++;}
  for(int k=1;k<=3;k++){ int idx[3]; for(int i=0;i<k;i++) idx[i]=i;
    for(;;){ unsigned A[MAXN]; for(int v=0;v<n;v++) A[v]=adjm[v]; for(int i=0;i<k;i++){ A[eu[idx[i]]]&=~(1u<<ev[idx[i]]); A[ev[idx[i]]]&=~(1u<<eu[idx[i]]); }
      unsigned seen=0, full=(n==32)?0xffffffffu:((1u<<n)-1); int cyccomps=0, comps=0;
      while(seen!=full){ int s0=__builtin_ctz(~seen & full); unsigned comp=1u<<s0, fr=comp; while(fr){ unsigned nf=0; for(unsigned t=fr;t;t&=t-1) nf|=A[__builtin_ctz(t)]; nf&=~comp; comp|=nf; fr=nf; }
        seen|=comp; comps++; int nv=__builtin_popcount(comp), de=0; for(unsigned t=comp;t;t&=t-1) de+=__builtin_popcount(A[__builtin_ctz(t)]); if(de/2>=nv) cyccomps++; }
      if(comps>=2 && cyccomps>=2) return k;
      int i=k-1; while(i>=0 && idx[i]==m-k+i) i--; if(i<0) break; idx[i]++; for(int j=i+1;j<k;j++) idx[j]=idx[j-1]+1; } }
  return 4; }
static long long c4cnt=0,c4V1=0,c4V2=0; static double c4min=9; static char c4minline[512]; static long long c4hist[8];
static const double TAU2=2.6180339887498949;
#ifndef LO
#define LO 2.55
#define HI 3.0
#endif
static long long cnt=0,with1=0,with2=0,noconv=0,bad=0; static double minroot=9; static char minline[512];
static long long hist[8]; static double maxroot=0; static char maxline[512];
static int dumpall=0;
static void emit(const char*line,int E,val tot){
  cnt++; int d=E-n+1; ll c[NL]; for(int i=0;i<NL;i++) c[i]=tot.v[i];
  if(d<0||d>=NL||c[d]!=1){ bad++; printf("BAD %s\n",line); return; }
  for(int i=d+1;i<NL;i++) if(c[i]) { bad++; printf("BAD %s\n",line); return; }
  /* deflate exact roots at 1 and 2 */
  int mult[5]={0};
  for(int r=4;r>=1;r--) for(;;){ if(d==0) break; __int128 v=0; for(int i=d;i>=0;i--) v=v*r+c[i]; if(v!=0) break;
    ll b[NL]; b[d-1]=c[d]; for(int i=d-1;i>=1;i--) b[i-1]=c[i]+r*b[i]; for(int i=0;i<d;i++) c[i]=b[i]; c[d]=0; d--; mult[r]++; }
  int m1=mult[1], m2=mult[2];
  int V=descartes(c,d); if(V>=2) withV2++; if(V==1) withV1++;
  int k=0; double rr[NL]; int nr=0;
  if(d>0){ double cd[NL]; for(int i=0;i<=d;i++) cd[i]=(double)c[i]; double complex z[NL]; int ok=aberth(cd,d,z); if(ok!=1) noconv++;
    for(int i=0;i<d;i++){ double re=creal(z[i]), im=cimag(z[i]); if(fabs(im)<1e-5 && re>LO && re<HI){ k++; rr[nr++]=re; } } }
  if(k>=1){ with1++; double mn=9; for(int i=0;i<nr;i++) if(rr[i]<mn) mn=rr[i]; if(mn<minroot){minroot=mn; strcpy(minline,line);} 
    double mx=0; for(int i=0;i<nr;i++) if(rr[i]>mx) mx=rr[i]; if(mx>maxroot){maxroot=mx; strcpy(maxline,line);} }
  if(k>=2) with2++;
  int ce=-1; if(0){ ce=cycec(); if(ce==4){ c4cnt++; if(V==1) c4V1++; if(V>=2) c4V2++;
      if(k>=1){ double mn=9; for(int i=0;i<nr;i++) if(rr[i]<mn) mn=rr[i]; if(mn<c4min){c4min=mn; strcpy(c4minline,line);} double th[8]={2.1,2.2,2.3,2.4,2.5,2.55,2.6,9}; for(int j=0;j<8;j++) if(mn<th[j]){ c4hist[j]++; break; } } } }
  if(V>=1 || k>=1 || dumpall>=2){ printf("%s ce=%d k=%d V=%d mult1234=%d,%d,%d,%d roots",line,ce,k,V,mult[1],mult[2],mult[3],mult[4]); for(int i=0;i<nr;i++) printf(" %.10f",rr[i]); printf(" poly"); for(int i=0;i<=E-n+1;i++) printf(" %lld",tot.v[i]); printf("\n"); }
}
static void summary(void){ printf("MAXROOT_in_window %.12f %s\n",maxroot,maxline); printf("SUMMARY descartesV1 %lld V>=2 %lld count %lld with_root_in_(2,tau2) %lld with_>=2 %lld noconv %lld bridge(F=0) %lld minroot %.10f %s hist(<2.1,2.2,2.3,2.4,2.5,2.55,2.6,tau2)",withV1,withV2,cnt,with1,with2,noconv,bad,minroot,minline); for(int j=0;j<8;j++) printf(" %lld",hist[j]); printf("\nSUMMARY_C4EC with_root(DescartesV>=1) %lld V1 %lld V>=2 %lld minroot %.10f %s hist",c4cnt,c4V1,c4V2,c4min,c4minline); for(int j=0;j<8;j++) printf(" %lld",c4hist[j]); printf("\n"); }
int main(int argc,char**argv){ if(argc>1) dumpall=atoi(argv[1]);
  
  char line[512];
  while(fgets(line,sizeof line,stdin)){ int L=strlen(line); while(L&&(line[L-1]=='\n'||line[L-1]=='\r')) line[--L]=0; if(!L||parse(line)) continue;
    int E=0; for(int v=0;v<n;v++) E+=dg[v]; E/=2;
    /* vertex order: greedy max back-degree */
    int order[MAXN], added[MAXN]={0}, nadded[MAXN]={0}; order[0]=0; added[0]=1; for(int t=0;t<dg[0];t++) nadded[nb[0][t]]++;
    for(int s=1;s<n;s++){ int best=-1; for(int v=0;v<n;v++) if(!added[v] && (best<0 || nadded[v]>nadded[best])) best=v; order[s]=best; added[best]=1; for(int t=0;t<dg[best];t++) nadded[nb[best][t]]++; }
    int pos[MAXN]; for(int s=0;s<n;s++) pos[order[s]]=s;
    cur=0; clear(0); clear(1); nf=0; val one; for(int i=0;i<NL;i++) one.v[i]=0; one.v[0]=1;
    put(cur,0,one); int maxf=0;
    for(int s=0;s<n;s++){ int v=order[s];
      /* add v as new block at position nf */
      int nt=1-cur; clear(nt);
      for(int i=0;i<ns[cur];i++){ int h=list[cur][i]; u64 k=key[cur][h]; int l[16]; int mx=-1; for(int p=0;p<nf;p++){ l[p]=lab(k,p); if(l[p]>mx) mx=l[p]; } l[nf]=mx+1; put(nt,canon(l,nf+1),sval[cur][h]); }
      cur=nt; fr[nf++]=v; if(nf>maxf) maxf=nf; if(nf>15){ fprintf(stderr,"frontier too big\n"); exit(1);} 
      /* edges to earlier vertices */
      for(int t=0;t<dg[v];t++){ int u=nb[v][t]; if(pos[u]>s) continue;
        int pu=-1; for(int p=0;p<nf;p++) if(fr[p]==u) pu=p; int pv=nf-1;
        nt=1-cur; clear(nt);
        for(int i=0;i<ns[cur];i++){ int h=list[cur][i]; u64 k=key[cur][h]; val w=sval[cur][h];
          put(nt,k,vneg(w)); /* exclude edge */
          int a=lab(k,pu), b=lab(k,pv);
          if(a==b) put(nt,k,vmulq(w)); else { int l[16]; for(int p=0;p<nf;p++){ l[p]=lab(k,p); if(l[p]==b) l[p]=a; } put(nt,canon(l,nf),w); } }
        cur=nt; }
      /* remove finished frontier vertices */
      for(int p=nf-1;p>=0;p--){ int x=fr[p]; int done=1; for(int t=0;t<dg[x];t++) if(pos[nb[x][t]]>s) done=0; if(!done) continue;
        nt=1-cur; clear(nt);
        for(int i=0;i<ns[cur];i++){ int h=list[cur][i]; u64 k=key[cur][h]; int l[16],m=0; for(int q=0;q<nf;q++) if(q!=p) l[m++]=lab(k,q); put(nt,canon(l,m),sval[cur][h]); }
        cur=nt; for(int q=p;q<nf-1;q++) fr[q]=fr[q+1]; nf--; } }
    val tot; for(int i=0;i<NL;i++) tot.v[i]=0; for(int i=0;i<ns[cur];i++) tot=vadd(tot,sval[cur][list[cur][i]]);
    emit(line,E,tot); }
  summary(); return 0; }
