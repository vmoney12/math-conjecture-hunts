// Burcroff–O'Brien Q8.1 search: tree T, leaf v, D(T), D(T-v) both unimodal, every mode of one at distance >=2 from every mode of the other.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
static int n, par[40], deg[40];
static ll A[40][41], B[40][41], C[40][41]; static int dg[40];
static void mul(ll*r,const ll*a,int da,const ll*b,int db){ static ll t[82]; memset(t,0,sizeof(ll)*(da+db+1)); for(int i=0;i<=da;i++) if(a[i]) for(int j=0;j<=db;j++) t[i+j]+=a[i]*b[j]; memcpy(r,t,sizeof(ll)*(da+db+1)); }
// domination polynomial of tree with vertex `skip` removed (skip=-1 none). result in out, returns degree
static int dompoly(int skip, ll*out){
  int root = 0; if(skip==0){ for(int v=1;v<n;v++) if(par[v]==0){root=v;break;} }
  for(int v=0;v<n;v++){ if(v==skip)continue; memset(A[v],0,sizeof(ll)*(n+1)); memset(B[v],0,sizeof(ll)*(n+1)); memset(C[v],0,sizeof(ll)*(n+1)); A[v][1]=1; C[v][0]=1; dg[v]=1; }
  static ll s1[41],s2[41],t1[41],t2[41];
  for(int v=n-1;v>=0;v--){ if(v==skip) continue; int p=par[v]; if(v==root) continue; if(p==skip) p=root; // only when skip==0: children of 0 attach to new root
    if(p==v) continue;
    // combine child v into parent p
    int d=dg[v], dp=dg[p];
    for(int i=0;i<=d;i++){ s1[i]=A[v][i]+B[v][i]+C[v][i]; s2[i]=A[v][i]+B[v][i]; }
    mul(A[p],A[p],dp,s1,d);
    mul(t1,B[p],dp,s2,d); mul(t2,C[p],dp,A[v],d); for(int i=0;i<=dp+d;i++) t1[i]+=t2[i];
    mul(C[p],C[p],dp,B[v],d); memcpy(B[p],t1,sizeof(ll)*(dp+d+1));
    dg[p]=dp+d; }
  int d=dg[root]; for(int i=0;i<=d;i++) out[i]=A[root][i]+B[root][i];
  while(d>0 && out[d]==0) d--; return d; }
static int modes(const ll*p,int d,int*lo,int*hi){ // unimodal? returns 1 and the mode interval [lo,hi] (modes of a unimodal seq form an interval)
  int i=0; while(i<d && p[i+1]>=p[i]) i++; int j=i; while(j<d && p[j+1]<=p[j]) j++; if(j!=d) return 0;
  ll mx=0; for(int k=0;k<=d;k++) if(p[k]>mx) mx=p[k]; *lo=-1; for(int k=0;k<=d;k++) if(p[k]==mx){ if(*lo<0)*lo=k; *hi=k; }
  for(int k=*lo;k<=*hi;k++) if(p[k]!=mx) return 2; // non-interval modes (plateau broken) - flag
  return 1; }
int main(){ char line[512]; long trees=0, pairs=0, hits=0, nonuni=0, maxgap=-99;
  while(fgets(line,512,stdin)){ if(line[0]=='>')continue; char keep[512]; strcpy(keep,line); keep[strcspn(keep,"\n")]=0;
    n=0; char*t=strtok(line," \n"); while(t){ par[n]=atoi(t)-1; n++; t=strtok(NULL," \n"); } par[0]=0; trees++;
    memset(deg,0,sizeof deg); for(int v=1;v<n;v++){deg[v]++;deg[par[v]]++;}
    ll P[41]; int d=dompoly(-1,P); if(getenv("DUMP")){ printf("T %s :",keep); for(int i=0;i<=d;i++) printf(" %lld",P[i]); printf("\n"); for(int v=0;v<n;v++) if(deg[v]==1){ ll Q[41]; int dq=dompoly(v,Q); printf("L %d :",v+1); for(int i=0;i<=dq;i++) printf(" %lld",Q[i]); printf("\n"); } continue; } int lo,hi; int u=modes(P,d,&lo,&hi); if(u!=1){ nonuni++; if(u==0) printf("NONUNIMODAL_T %s\n",keep); continue; }
    for(int v=0;v<n;v++){ if(deg[v]!=1) continue; ll Q[41]; int dq=dompoly(v,Q); int l2,h2; int u2=modes(Q,dq,&l2,&h2); pairs++; if(u2!=1){ if(u2==0) printf("NONUNIMODAL_TV %s leaf %d\n",keep,v+1); continue; }
      int gap = (l2>hi)? l2-hi : (lo>h2? lo-h2 : 0); if(gap>maxgap) maxgap=gap;
      if(gap>=2){ hits++; printf("HIT %s leaf %d modesT [%d,%d] modesTv [%d,%d]\n",keep,v+1,lo,hi,l2,h2); } } }
  fprintf(stderr,"trees %ld leafpairs %ld nonunimodalT %ld hits %ld maxgap %ld\n",trees,pairs,nonuni,hits,maxgap); return 0; }
