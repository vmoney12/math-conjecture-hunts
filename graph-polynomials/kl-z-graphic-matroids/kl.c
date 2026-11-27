// Kazhdan-Lusztig and Z-polynomials of graphic matroids.
// Lattice of flats of M(G) for connected simple G = partitions of V into blocks inducing connected subgraphs.
// Recursion (EPW): t^d P(1/t) - P(t) = sum_{F != empty} chi_{M|F}(t) P_{M/F}(t), d = n-1.
// Z(t) = sum_F t^{rk F} P_{M/F}(t).
// Class data for all connected graphs on <= 8 vertices are looked up via full labeled tables.
// usage: kl build cache.bin classes.txt      (reads c1.g6..c8.g6 in cwd)
//        kl run cache.bin < graphs.g6 > out.txt   (graphs on 9 vertices)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
typedef long long ll;
#define MAXM 8
#define MAXN 9
#define PD 5
#define CD 10
static uint16_t *T[MAXM+1];
static int ncls[MAXM+1];
static ll *CHI[MAXM+1]; // ncls*CD
static ll *PP[MAXM+1];  // ncls*PD
static int pos[MAXN+1][MAXN+1];
static size_t tsize(int m){ return (size_t)1 << (m*(m-1)/2); }

static int readg6(const char *s, int *adj){
  int n=s[0]-63; for(int i=0;i<n;i++) adj[i]=0;
  int k=0; const char *p=s+1; int bits=0,val=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){
    if(bits==0){ val=*p++-63; bits=6; }
    bits--; if((val>>bits)&1){ adj[i]|=1<<j; adj[j]|=1<<i; }
    k++;
  }
  return n;
}

// per-graph working state
static int gn, gadj[MAXN];
static char conn[1<<MAXN];
static int nbr[1<<MAXN];
static const ll *schi[1<<MAXN]; // chi coefficients of induced subgraph (size>=2, size<gn)
static int ssz[1<<MAXN];
static ll one_chi[CD]={1};
static int blk[MAXN], bnb[MAXN], nb;
static ll chiprod[MAXN+1][CD]; static int chideg[MAXN+1];
static ll R[2*CD], Z[2*CD], chiacc[CD];
static long long nleaf;

static void leaf(void){
  nleaf++;
  int n=gn;
  if(nb==n){ chiacc[n-1]+=1; return; }          // F = empty
  if(nb==1){ Z[n-1]+=1; return; }                // F = E (chi_M added later)
  int rk=n-nb;
  const ll *cf=chiprod[nb];                       // chi_{M|F}, degree rk
  chiacc[nb-1]+=cf[0];                            // mu(empty,F) = constant term
  int idx=0;
  for(int j=1;j<nb;j++) for(int i=0;i<j;i++) if(bnb[i]&blk[j]) idx|=1<<pos[i][j];
  int id=T[nb][idx];
  const ll *pq=PP[nb]+(size_t)id*PD;
  for(int a=0;a<=rk;a++) if(cf[a]) for(int b=0;b<PD;b++) if(pq[b]) R[a+b]+=cf[a]*pq[b];
  for(int b=0;b<PD;b++) Z[rk+b]+=pq[b];
}

static void rec(int U){
  if(!U){ leaf(); return; }
  int v=__builtin_ctz(U); int rest=U&~(1<<v);
  for(int s=rest;;s=(s-1)&rest){
    int B=s|(1<<v);
    if(conn[B]){
      const ll *c=schi[B]; int bd=ssz[B]-1;
      int d0=chideg[nb];
      if(B!=(1<<gn)-1){
        ll *dst=chiprod[nb+1]; memset(dst,0,sizeof(ll)*CD);
        for(int a=0;a<=d0;a++) if(chiprod[nb][a]) for(int b=0;b<=bd;b++) dst[a+b]+=chiprod[nb][a]*c[b];
        chideg[nb+1]=d0+bd;
      }
      blk[nb]=B; bnb[nb]=nbr[B]; nb++;
      rec(U&~B);
      nb--;
    }
    if(!s) break;
  }
}

// compute chi (CD coeffs, degree n-1), P (PD coeffs), Z (2*CD) for connected graph; returns 0 if ok
static int compute(int n, const int *adj, ll *chi, ll *P, ll *Zo){
  gn=n; for(int i=0;i<n;i++) gadj[i]=adj[i];
  if(n==1){ for(int i=0;i<CD;i++) chi[i]=0; chi[0]=1; for(int i=0;i<PD;i++) P[i]=0; P[0]=1; for(int i=0;i<2*CD;i++) Zo[i]=0; Zo[0]=1; return 0; }
  int full=(1<<n)-1;
  for(int S=1;S<=full;S++){
    int nbm=0; for(int i=0;i<n;i++) if(S>>i&1) nbm|=adj[i]; nbr[S]=nbm&~S;
    // connectivity
    int v=__builtin_ctz(S), seen=1<<v, fr=seen;
    while(fr){ int nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=adj[i]; nf&=S&~seen; seen|=nf; fr=nf; }
    conn[S]=(seen==S);
    int b=__builtin_popcount(S); ssz[S]=b;
    if(!conn[S]){ schi[S]=0; continue; }
    if(b==1){ schi[S]=one_chi; continue; }
    if(S==full){ schi[S]=one_chi; continue; } // unused
    int vs[MAXN],k=0; for(int i=0;i<n;i++) if(S>>i&1) vs[k++]=i;
    int idx=0; for(int j=1;j<b;j++) for(int i=0;i<j;i++) if(adj[vs[i]]>>vs[j]&1) idx|=1<<pos[i][j];
    int id=T[b][idx];
    schi[S]=CHI[b]+(size_t)id*CD;
  }
  memset(R,0,sizeof R); memset(Z,0,sizeof Z); memset(chiacc,0,sizeof chiacc);
  memset(chiprod[0],0,sizeof(ll)*CD); chiprod[0][0]=1; chideg[0]=0; nb=0;
  rec(full);
  // chi_M(t) = sum_F mu(empty,F) t^{nb-1}; constant term from chi(1)=0
  ll s=0; for(int i=1;i<n;i++) s+=chiacc[i]; chiacc[0]=-s;
  for(int i=0;i<CD;i++) chi[i]=(i<n)?chiacc[i]:0;
  for(int i=0;i<n;i++) R[i]+=chi[i];
  int d=n-1, bad=0;
  for(int i=0;i<PD;i++) P[i]=0;
  for(int i=0;2*i<d;i++){ if(i>=PD){ if(R[i]) bad|=1; continue; } P[i]=-R[i]; }
  if(d==0) P[0]=1;
  for(int i=0;i<=d;i++){
    if(2*i>d){ ll want=(d-i<PD)?P[d-i]:0; if(R[i]!=want) bad|=2; }
    if(2*i==d && d>0 && R[i]!=0) bad|=4;
  }
  for(int b=0;b<PD;b++) Z[b]+=P[b];
  for(int i=0;i<2*CD;i++) Zo[i]=Z[i];
  for(int i=0;i<=d;i++) if(Z[i]!=Z[d-i]) bad|=8;
  for(int i=d+1;i<2*CD;i++) if(Z[i]) bad|=16;
  return bad;
}

static int build(const char *cache, const char *clsout){
  FILE *co=fopen(clsout,"w");
  for(int m=1;m<=MAXM;m++){
    char fn[64]; sprintf(fn,"c%d.g6",m);
    FILE *f=fopen(fn,"r"); if(!f){ perror(fn); return 1; }
    char line[256]; int cnt=0;
    while(fgets(line,sizeof line,f)) cnt++;
    rewind(f);
    ncls[m]=cnt; CHI[m]=calloc((size_t)cnt*CD,sizeof(ll)); PP[m]=calloc((size_t)cnt*PD,sizeof(ll));
    T[m]=malloc(tsize(m)*sizeof(uint16_t)); memset(T[m],0xff,tsize(m)*sizeof(uint16_t));
    int id=0; long long filled=0;
    while(fgets(line,sizeof line,f)){
      line[strcspn(line,"\n")]=0;
      int adj[MAXN]; int n=readg6(line,adj); if(n!=m){ fprintf(stderr,"bad n\n"); return 1; }
      ll Zt[2*CD];
      int bad=compute(n,adj,CHI[m]+(size_t)id*CD,PP[m]+(size_t)id*PD,Zt);
      if(bad){ fprintf(stderr,"CHECKFAIL %s %d\n",line,bad); }
      fprintf(co,"%s P",line); for(int i=0;i<PD;i++) fprintf(co," %lld",PP[m][(size_t)id*PD+i]);
      fprintf(co," Z"); for(int i=0;i<m;i++) fprintf(co," %lld",Zt[i]);
      fprintf(co," chi"); for(int i=0;i<m;i++) fprintf(co," %lld",CHI[m][(size_t)id*CD+i]);
      fprintf(co,"\n");
      // fill all labelings (Heap's algorithm)
      int eu[64],ev[64],ne=0; for(int j=1;j<m;j++) for(int i=0;i<j;i++) if(adj[i]>>j&1){eu[ne]=i;ev[ne]=j;ne++;}
      int p[MAXM],c[MAXM]; for(int i=0;i<m;i++){p[i]=i;c[i]=0;}
      #define DOPERM { unsigned idx=0; for(int e=0;e<ne;e++){ int a=p[eu[e]],b=p[ev[e]]; if(a>b){int t=a;a=b;b=t;} idx|=1u<<pos[a][b]; } if(T[m][idx]==0xffff){T[m][idx]=id;filled++;} else if(T[m][idx]!=id){ fprintf(stderr,"COLLISION m=%d\n",m); return 1; } }
      DOPERM
      int i=1;
      while(i<m){
        if(c[i]<i){ if(i%2==0){int t=p[0];p[0]=p[i];p[i]=t;} else {int t=p[c[i]];p[c[i]]=p[i];p[i]=t;} DOPERM c[i]++; i=1; }
        else { c[i]=0; i++; }
      }
      id++;
    }
    fclose(f);
    fprintf(stderr,"m=%d classes=%d labeled-connected=%lld\n",m,cnt,filled);
  }
  fclose(co);
  FILE *out=fopen(cache,"wb");
  fwrite(ncls,sizeof ncls,1,out);
  for(int m=1;m<=MAXM;m++){ fwrite(CHI[m],sizeof(ll),(size_t)ncls[m]*CD,out); fwrite(PP[m],sizeof(ll),(size_t)ncls[m]*PD,out); }
  for(int m=1;m<=MAXM;m++) fwrite(T[m],sizeof(uint16_t),tsize(m),out);
  fclose(out);
  return 0;
}

static int load(const char *cache){
  int fd=open(cache,O_RDONLY); if(fd<0){ perror(cache); return 1; }
  struct stat st; fstat(fd,&st);
  char *base=mmap(0,st.st_size,PROT_READ,MAP_SHARED,fd,0);
  char *q=base; memcpy(ncls,q,sizeof ncls); q+=sizeof ncls;
  for(int m=1;m<=MAXM;m++){ CHI[m]=(ll*)q; q+=sizeof(ll)*(size_t)ncls[m]*CD; PP[m]=(ll*)q; q+=sizeof(ll)*(size_t)ncls[m]*PD; }
  for(int m=1;m<=MAXM;m++){ T[m]=(uint16_t*)q; q+=sizeof(uint16_t)*tsize(m); }
  return 0;
}

int main(int argc,char **argv){
  for(int j=1;j<=MAXN;j++) for(int i=0;i<j;i++){ pos[i][j]=j*(j-1)/2+i; pos[j][i]=pos[i][j]; }
  if(argc>=4 && !strcmp(argv[1],"build")) return build(argv[2],argv[3]);
  if(argc>=3 && !strcmp(argv[1],"run")){
    if(load(argv[2])) return 1;
    char line[256]; long cnt=0, badc=0;
    while(fgets(line,sizeof line,stdin)){
      line[strcspn(line,"\n")]=0; if(!line[0]) continue;
      int adj[MAXN]; int n=readg6(line,adj); if(n>MAXN){ fprintf(stderr,"too big\n"); return 1; }
      ll chi[CD],P[PD],Zt[2*CD];
      int bad=compute(n,adj,chi,P,Zt);
      if(bad){ badc++; fprintf(stderr,"CHECKFAIL %s %d\n",line,bad); }
      printf("%s P",line); for(int i=0;i<PD;i++) printf(" %lld",P[i]);
      printf(" Z"); for(int i=0;i<n;i++) printf(" %lld",Zt[i]);
      printf("\n"); cnt++;
    }
    fprintf(stderr,"done %ld graphs, %ld checkfail, leaves %lld\n",cnt,badc,nleaf);
    return 0;
  }
  fprintf(stderr,"usage\n"); return 1;
}
