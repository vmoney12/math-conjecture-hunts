// feat: read graph6 from stdin, write binary records: 48-byte g6 string + K doubles
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef uint32_t set;
static int n; static set adj[32]; static int deg[32];
#define POP(x) __builtin_popcount(x)
#define LOW(x) __builtin_ctz(x)
static int parse(const char *s){
  n = s[0]-63; if(n<1||n>32) return 0;
  for(int i=0;i<n;i++) adj[i]=0;
  int k=0; const char *p=s+1; int bits=0, cur=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){
    if(bits==0){ cur=*p++ - 63; bits=6; }
    bits--; if((cur>>bits)&1){ adj[i]|=1u<<j; adj[j]|=1u<<i; }
    k++;
  }
  for(int i=0;i<n;i++) deg[i]=POP(adj[i]);
  return 1;
}
// max independent set size in subset S
static int mis(set S){
  if(!S) return 0;
  // vertex of min degree within S
  int best=-1,bd=99; for(set T=S;T;T&=T-1){int v=LOW(T); int d=POP(adj[v]&S); if(d<bd){bd=d;best=v;} if(d<=1)break;}
  if(bd<=1) return 1+mis(S & ~(adj[best]|(1u<<best)));
  // branch: include best, or include some neighbor (exclude best)
  int bv=-1,bdd=-1; for(set T=S;T;T&=T-1){int v=LOW(T); int d=POP(adj[v]&S); if(d>bdd){bdd=d;bv=v;}}
  int r1=1+mis(S & ~(adj[bv]|(1u<<bv)));
  int r2=mis(S & ~(1u<<bv));
  return r1>r2?r1:r2;
}
static int matching(set S){
  if(POP(S)<2) return 0;
  // leaf rule
  for(set T=S;T;T&=T-1){int v=LOW(T); set N=adj[v]&S; int d=POP(N); if(d==0) return matching(S&~(1u<<v)); if(d==1){int u=LOW(N); return 1+matching(S&~((1u<<u)|(1u<<v)));}}
  int v=LOW(S); set N=adj[v]&S; int best=matching(S&~(1u<<v));
  for(set T=N;T;T&=T-1){int u=LOW(T); int r=1+matching(S&~((1u<<u)|(1u<<v))); if(r>best)best=r;}
  return best;
}
static int col[32];
static int colorable(int v,int k){
  if(v==n) return 1;
  for(int c=0;c<k;c++){ int ok=1; for(set T=adj[v]&((1u<<v)-1);T;T&=T-1){ if(col[LOW(T)]==c){ok=0;break;} } if(ok){col[v]=c; if(colorable(v+1,k)) return 1;} if(c>=v) break; }
  return 0;
}
static int gbest;
static void dom(set D, set dominated, int cnt){
  set all=(n==32)?0xffffffffu:((1u<<n)-1);
  if(dominated==all){ if(cnt<gbest) gbest=cnt; return; }
  if(cnt+1>=gbest) return;
  // pick undominated vertex with fewest closed-neighborhood choices
  set U=all&~dominated; int bv=-1,bc=99;
  for(set T=U;T;T&=T-1){int v=LOW(T); int c=POP(adj[v])+1; if(c<bc){bc=c;bv=v;}}
  // lower bound: need at least ceil(|U|/(maxdeg+1))
  int md=0; for(int i=0;i<n;i++) if(deg[i]>md) md=deg[i];
  int lb=(POP(U)+md)/(md+1); if(cnt+lb>=gbest) return;
  set C=adj[bv]|(1u<<bv);
  for(set T=C;T;T&=T-1){int u=LOW(T); dom(D|(1u<<u), dominated|adj[u]|(1u<<u), cnt+1);}
}
int main(int argc,char**argv){
  int full = (argc>1 && strcmp(argv[1],"-fast")!=0);
  if(argc>1 && strcmp(argv[1],"-fast")==0) full=0; else full=1;
  char line[256];
  // fields
  enum {F_N,F_M,F_MIND,F_MAXD,F_PEND,F_DIAM,F_RAD,F_W,F_GIRTH,F_ALPHA,F_OMEGA,F_NU,F_CHI,F_GAMMA,F_TRI,
        F_M1,F_M2,F_F,F_R,F_RM1,F_H,F_SC,F_GA,F_ABC,F_AZI,F_SO,F_SORED,F_ESO,F_EU,F_SDD,F_ISI,F_IRR,F_SIGMA,F_ID,F_IRRT,F_LPI1,F_LPI2,F_R12,F_NMAXD,F_NMIND,F_HSO,F_CDSO,F_DSO,F_ASO,F_MAXDIFF,K};
  double v[K]; char g6[48];
  while(fgets(line,sizeof line,stdin)){
    int L=strlen(line); while(L&&(line[L-1]=='\n'||line[L-1]=='\r')) line[--L]=0;
    if(L==0||line[0]=='>') continue;
    if(!parse(line)) continue;
    memset(g6,0,48); strncpy(g6,line,47);
    for(int i=0;i<K;i++) v[i]=NAN;
    int m=0,mind=99,maxd=0,pend=0; for(int i=0;i<n;i++){m+=deg[i]; if(deg[i]<mind)mind=deg[i]; if(deg[i]>maxd)maxd=deg[i]; if(deg[i]==1)pend++;} m/=2;
    int nmaxd=0,nmind=0; for(int i=0;i<n;i++){ if(deg[i]==maxd)nmaxd++; if(deg[i]==mind)nmind++; }
    v[F_N]=n; v[F_M]=m; v[F_MIND]=mind; v[F_MAXD]=maxd; v[F_PEND]=pend; v[F_NMAXD]=nmaxd; v[F_NMIND]=nmind;
    // distances
    long W=0; int diam=0,rad=99,conn=1;
    for(int s=0;s<n;s++){ set seen=1u<<s, fr=seen; int d=0, ecc=0; while(fr){ set nf=0; for(set T=fr;T;T&=T-1) nf|=adj[LOW(T)]; nf&=~seen; if(!nf)break; d++; W+=(long)d*POP(nf); seen|=nf; fr=nf; ecc=d;} if(POP(seen)!=n) conn=0; if(ecc>diam)diam=ecc; if(ecc<rad)rad=ecc; }
    if(conn){ v[F_DIAM]=diam; v[F_RAD]=rad; v[F_W]=W/2; }
    // girth
    int girth=999; for(int s=0;s<n;s++){ int dist[32],par[32],q[32],h=0,t=0; for(int i=0;i<n;i++)dist[i]=-1; dist[s]=0;par[s]=-1;q[t++]=s; while(h<t){int u=q[h++]; for(set T=adj[u];T;T&=T-1){int w=LOW(T); if(dist[w]<0){dist[w]=dist[u]+1;par[w]=u;q[t++]=w;} else if(par[u]!=w){int c=dist[u]+dist[w]+1; if(c<girth)girth=c;}}}}
    v[F_GIRTH]= girth==999? INFINITY : girth;
    int tri=0; for(int i=0;i<n;i++) for(set T=adj[i]&~((2u<<i)-1);T;T&=T-1){int j=LOW(T); tri+=POP(adj[i]&adj[j]&~((2u<<j)-1));}
    v[F_TRI]=tri;
    if(full){
      set all=(n==32)?0xffffffffu:((1u<<n)-1);
      v[F_ALPHA]=mis(all);
      // clique via complement
      set sv[32]; for(int i=0;i<n;i++) sv[i]=adj[i]; for(int i=0;i<n;i++) adj[i]=all&~sv[i]&~(1u<<i);
      v[F_OMEGA]=mis(all); for(int i=0;i<n;i++) adj[i]=sv[i];
      v[F_NU]=matching(all);
      if(m==n-1 && conn) v[F_CHI]= n>1?2:1; else { int k=1; while(!colorable(0,k)) k++; v[F_CHI]=k; }
      gbest=n+1; dom(0,0,0); v[F_GAMMA]=gbest;
    }
    double M1=0,F=0,ID=0; for(int i=0;i<n;i++){ M1+=deg[i]*deg[i]; F+=(double)deg[i]*deg[i]*deg[i]; if(deg[i]) ID+=1.0/deg[i]; }
    double HSO=0,CDSO=0,DSO=0,ASO=0,MAXDIFF=0; double M2=0,R=0,RM1=0,H=0,SC=0,GA=0,ABC=0,AZI=0,SO=0,SOR=0,ESO=0,EU=0,SDD=0,ISI=0,IRR=0,SIG=0,LP2=0,R12=0;
    for(int i=0;i<n;i++) for(set T=adj[i]&~((2u<<i)-1);T;T&=T-1){ int j=LOW(T); double a=deg[i],b=deg[j];
      M2+=a*b; R+=1/sqrt(a*b); RM1+=1/(a*b); H+=2/(a+b); SC+=1/sqrt(a+b); GA+=2*sqrt(a*b)/(a+b);
      ABC+=sqrt((a+b-2)/(a*b)); if(a+b>2) AZI+=pow(a*b/(a+b-2),3); else AZI=NAN;
      SO+=sqrt(a*a+b*b); SOR+=sqrt((a-1)*(a-1)+(b-1)*(b-1)); ESO+=(a+b)*sqrt(a*a+b*b); EU+=sqrt(a*a+b*b+a*b);
      SDD+=(a*a+b*b)/(a*b); ISI+=a*b/(a+b); IRR+=fabs(a-b); SIG+=(a-b)*(a-b); LP2+=log(a*b); R12+=sqrt(a*b); double so=sqrt(a*a+b*b); HSO+=so/(a<b?a:b); CDSO+=so/(a>b?a:b); DSO+=so/(a+b); if(a+b>2) ASO+=sqrt((a*a+b*b)/(a+b-2)); else ASO=NAN; if(fabs(a-b)>MAXDIFF) MAXDIFF=fabs(a-b); }
    double IRRT=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) IRRT+=abs(deg[i]-deg[j]);
    double LP1=0; for(int i=0;i<n;i++) if(deg[i]) LP1+=2*log(deg[i]);
    v[F_M1]=M1;v[F_M2]=M2;v[F_F]=F;v[F_R]=R;v[F_RM1]=RM1;v[F_H]=H;v[F_SC]=SC;v[F_GA]=GA;v[F_ABC]=ABC;v[F_AZI]=AZI;v[F_SO]=SO;v[F_SORED]=SOR;v[F_ESO]=ESO;v[F_EU]=EU;v[F_SDD]=SDD;v[F_ISI]=ISI;v[F_IRR]=IRR;v[F_SIGMA]=SIG;v[F_ID]=ID;v[F_IRRT]=IRRT;v[F_LPI1]=LP1;v[F_LPI2]=LP2;v[F_R12]=R12; v[F_HSO]=HSO; v[F_CDSO]=CDSO; v[F_DSO]=DSO; v[F_ASO]=ASO; v[F_MAXDIFF]=MAXDIFF;
    fwrite(g6,1,48,stdout); fwrite(v,sizeof(double),K,stdout);
  }
  return 0;
}
