// e-positivity of trees: X_T = sum_S (-1)^{|S|} p_{lambda(S)}, converted to e-basis.
// stdin: nauty-gentreeg -p lines. argv: n petable mode(0=class only,1=all with a deg-4 vertex) [dump]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef __int128 i128;
#define MAXN 26
static int n, NP, part[1000][MAXN], plen[1000];
static int *pe_idx[1000], *pe_cnt; static long long *pe_val[1000];
static uint64_t h1[MAXN+2], h2[MAXN+2];
static int par[MAXN], comp[MAXN], csize[MAXN], ncomp;
#define HS (1<<16)
static uint64_t K1[HS],K2[HS]; static long long CNT[HS]; static int USED[HS], REP[HS], nused;
static int repsz[HS][MAXN], replen[HS];
static uint64_t H1,H2;
static void leaf(void){
  uint64_t s=H1^(H2*0x9E3779B97F4A7C15ULL); unsigned i=(unsigned)(s>>40)&(HS-1);
  while(USED[i] && (K1[i]!=H1||K2[i]!=H2)) i=(i+1)&(HS-1);
  long long sg=((n-ncomp)&1)?-1:1;
  if(!USED[i]){USED[i]=1;K1[i]=H1;K2[i]=H2;CNT[i]=0;REP[nused++]=i;replen[i]=ncomp;for(int c=0;c<ncomp;c++)repsz[i][c]=csize[c];}
  CNT[i]+=sg;
}
static void rec(int v){
  if(v==n){leaf();return;}
  // new component
  comp[v]=ncomp; csize[ncomp]=1; ncomp++; H1+=h1[1]; H2+=h2[1];
  rec(v+1);
  ncomp--; H1-=h1[1]; H2-=h2[1];
  // join parent's component
  int c=comp[par[v]], s=csize[c]; comp[v]=c; csize[c]=s+1;
  H1+=h1[s+1]-h1[s]; H2+=h2[s+1]-h2[s];
  rec(v+1);
  csize[c]=s; H1-=h1[s+1]-h1[s]; H2-=h2[s+1]-h2[s];
}
static int cmpd(const void*a,const void*b){return *(int*)b-*(int*)a;}
static int findpart(int *sz,int l){
  int t[MAXN]; memcpy(t,sz,l*sizeof(int)); qsort(t,l,sizeof(int),cmpd);
  for(int p=0;p<NP;p++) if(plen[p]==l && !memcmp(part[p],t,l*sizeof(int))) return p;
  return -1;
}
int main(int argc,char**argv){
  n=atoi(argv[1]); int mode=atoi(argv[3]); int dump=argc>4;
  FILE*f=fopen(argv[2],"r"); fscanf(f,"%d",&NP); char line[4096]; fgets(line,sizeof line,f);
  for(int p=0;p<NP;p++){fgets(line,sizeof line,f); char*q=line; int x,k,l=0; while(sscanf(q,"%d%n",&x,&k)==1){part[p][l++]=x;q+=k;} plen[p]=l;}
  for(int p=0;p<NP;p++){int m; fscanf(f,"%d",&m); pe_idx[p]=malloc(m*sizeof(int)); pe_val[p]=malloc(m*sizeof(long long)); for(int j=0;j<m;j++) fscanf(f,"%d %lld",&pe_idx[p][j],&pe_val[p][j]); plen[p]= plen[p]; part[p][MAXN-1]=m;}
  uint64_t x=88172645463325252ULL; for(int i=0;i<=MAXN+1;i++){x^=x<<13;x^=x>>7;x^=x<<17;h1[i]=x;x^=x<<13;x^=x>>7;x^=x<<17;h2[i]=x;}
  i128 *E=malloc(NP*sizeof(i128));
  long long trees=0,cls=0,epos=0; static long long negfreq[1000];
  while(fgets(line,sizeof line,stdin)){
    int a[MAXN],k,l=0,v; char*q=line; while(l<n && sscanf(q,"%d%n",&v,&k)==1){a[l++]=v;q+=k;} if(l<n) continue;
    trees++;
    for(int i=0;i<n;i++) par[i]=a[i]-1;
    int deg[MAXN]={0}; for(int i=1;i<n;i++){deg[i]++;deg[par[i]]++;}
    int maxd=0; for(int i=0;i<n;i++) if(deg[i]>maxd) maxd=deg[i];
    if(maxd<4 && mode!=2) continue;
    if(mode==0){ if(maxd!=4) continue; int ok=1;
      for(int u=0;u<n;u++) if(deg[u]==4){ int hasleaf=0; for(int w=0;w<n;w++){ if((par[w]==u||par[u]==w)&&w!=u&&deg[w]==1 && !(u==0&&w==0)) hasleaf=1;} if(!hasleaf) ok=0;}
      if(!ok) continue; }
    cls++;
    memset(USED,0,sizeof USED); nused=0; H1=H2=0; ncomp=0;
    comp[0]=0; csize[0]=1; ncomp=1; H1=h1[1]; H2=h2[1];
    rec(1);
    memset(E,0,NP*sizeof(i128));
    for(int r=0;r<nused;r++){int i=REP[r]; if(!CNT[i]) continue; int p=findpart(repsz[i],replen[i]); if(p<0){fprintf(stderr,"bad part\n");return 1;}
      int m=part[p][MAXN-1]; for(int j=0;j<m;j++) E[pe_idx[p][j]]+=(i128)CNT[i]*pe_val[p][j];}
    int neg=0; for(int p=0;p<NP;p++) if(E[p]<0){neg++; negfreq[p]++;}
    if(dump){ line[strcspn(line,"\n")]=0; printf("T %s",line); for(int p=0;p<NP;p++) if(E[p]){printf(" ("); for(int j=0;j<plen[p];j++) printf("%d%s",part[p][j],j+1<plen[p]?",":""); printf("):%lld",(long long)E[p]);} printf("\n"); }
    if(!neg){epos++; printf("EPOS %s",line); fflush(stdout);}
  }
  int best=0; for(int p=0;p<NP;p++) if(negfreq[p]>negfreq[best]) best=p;
  printf("n=%d trees=%lld tested=%lld ePositive=%lld mostOftenNegative=(",n,trees,cls,epos);
  for(int j=0;j<plen[best];j++) printf("%d%s",part[best][j],j+1<plen[best]?",":""); printf(") %lld\n",negfreq[best]);
  return 0;
}
