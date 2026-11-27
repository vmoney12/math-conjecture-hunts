/* Flow polynomial of a graph evaluated exactly at q1 = 3 - phi and q2 = 2 - phi, in Z[phi] (phi^2 = phi + 1).
   F(G,q) = sum_{A subset E} (-1)^{|E|-|A|} q^{nullity(A)}. Frontier (connectivity partition) transfer method.
   Input graph6 lines; output: g6 E a1 b1 a2 b2  meaning F(q1)=a1+b1*phi, F(q2)=a2+b2*phi.
   With argument "poly": instead evaluates at integer q = 0..K and prints values (for checking). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef long long ll; typedef uint64_t u64;
#define MAXN 32
#define NL 4
static int n; static unsigned adjm[MAXN]; static int nb[MAXN][MAXN], dg[MAXN];
static int parse(const char*s){int i=0; n=s[i++]-63; if(n>30) return -1; memset(adjm,0,sizeof adjm); memset(dg,0,sizeof dg); int bit=0,c=0;
 for(int j=1;j<n;j++) for(int a=0;a<j;a++){ if(bit==0){c=s[i++]-63;bit=6;} bit--; if((c>>bit)&1){adjm[a]|=1u<<j;adjm[j]|=1u<<a; nb[a][dg[a]++]=j; nb[j][dg[j]++]=a;} } return 0;}
/* lane arithmetic: values in Z[phi] for two points, or integers */
static int mode_int=0; static ll qint[NL];
typedef struct { ll v[NL]; } val;
static inline val vneg(val x){ for(int i=0;i<NL;i++) x.v[i]=-x.v[i]; return x; }
static inline val vadd(val x,val y){ for(int i=0;i<NL;i++) x.v[i]+=y.v[i]; return x; }
static inline val vmulq(val x){ val r;
  if(mode_int){ for(int i=0;i<NL;i++) r.v[i]=x.v[i]*qint[i]; return r; }
  /* (a+b phi)(c+d phi) = ac+bd + (ad+bc+bd) phi ; q1: c=3,d=-1 ; q2: c=2,d=-1 */
  ll a=x.v[0],b=x.v[1]; r.v[0]=3*a-b; r.v[1]=-a+3*b-b; a=x.v[2]; b=x.v[3]; r.v[2]=2*a-b; r.v[3]=-a+2*b-b; return r; }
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
int main(int argc,char**argv){
  if(argc>1){ mode_int=1; for(int i=0;i<NL;i++) qint[i]=atoll(argv[1+i<argc?1+i:1]); }
  char line[512];
  while(fgets(line,sizeof line,stdin)){ int L=strlen(line); while(L&&(line[L-1]=='\n'||line[L-1]=='\r')) line[--L]=0; if(!L||parse(line)) continue;
    int E=0; for(int v=0;v<n;v++) E+=dg[v]; E/=2;
    /* vertex order: greedy max back-degree */
    int order[MAXN], added[MAXN]={0}, nadded[MAXN]={0}; order[0]=0; added[0]=1; for(int t=0;t<dg[0];t++) nadded[nb[0][t]]++;
    for(int s=1;s<n;s++){ int best=-1; for(int v=0;v<n;v++) if(!added[v] && (best<0 || nadded[v]>nadded[best])) best=v; order[s]=best; added[best]=1; for(int t=0;t<dg[best];t++) nadded[nb[best][t]]++; }
    int pos[MAXN]; for(int s=0;s<n;s++) pos[order[s]]=s;
    cur=0; clear(0); clear(1); nf=0; val one; for(int i=0;i<NL;i++) one.v[i]=0; if(mode_int) for(int i=0;i<NL;i++) one.v[i]=1; else { one.v[0]=1; one.v[2]=1; }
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
    printf("%s %d",line,E); for(int i=0;i<NL;i++) printf(" %lld",tot.v[i]); printf("\n"); }
  return 0; }
