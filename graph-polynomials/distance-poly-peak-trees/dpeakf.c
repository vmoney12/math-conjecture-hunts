/* Collins peak conjecture for the normalized distance-polynomial coefficients of trees.
   For a tree T on n vertices, det(D - xI) = sum delta_k x^k and d_k = (-1)^{n-1} delta_k / 2^{n-k-2} (k=0..n-2).
   Graham-Lovasz: -2 D^{-1} = L - tau tau^T/(n-1), tau = 2 - deg. Then d_k = |r_{n-k}| with
   r(z) = (n-1) det(zI+L) - tau^T adj(zI+L) tau, computed exactly by a tree DP (adj_ij = det of A minus the i-j path).
   Reads sparse6 trees; for each n reports the range of peak positions (smallest and largest argmax). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 420
typedef long long ll; typedef long double LL;
static int n, deg[MAXN]; static int adj[MAXN][MAXN];
static int parse_el(char*s){ char*p=s+1; n=strtol(p,&p,10); for(int q=0;q<3;q++) strtol(p,&p,10); memset(deg,0,sizeof(int)*MAXN); for(int i=0;i<n-1;i++){ int u=strtol(p,&p,10), v=strtol(p,&p,10); adj[u][deg[u]++]=v; adj[v][deg[v]++]=u; } return 1; }
static int parse_s6(char*s){ if(s[0]=='E') return parse_el(s);
  if(s[0]!=':') return 0; s++; int N=s[0]-63; s++; int k=0; while((1<<k)<N) k++;
  int v=0; int bits=0, cur=0, pos=0; memset(deg,0,sizeof deg); n=N;
  int len=strlen(s); while(len>0&&(s[len-1]=='\n'||s[len-1]=='\r')) len--;
  #define NEXTBIT() ( (bits==0? (pos<len? (cur=s[pos++]-63,bits=6,1):(bits=-1,0)) :1), bits<0?-1:((cur>>(--bits))&1) )
  while(1){ int b=NEXTBIT(); if(b<0) break; int x=0; for(int i=0;i<k;i++){ int c=NEXTBIT(); if(c<0){x=-1;break;} x=(x<<1)|c; } if(x<0) break;
    if(b) v++; if(x>v) v=x; else { if(v>=N) break; adj[x][deg[x]++]=v; adj[v][deg[v]++]=x; } }
  return 1; }
typedef struct { int d; LL c[MAXN+2]; } poly;   /* d = degree bound (number of coeffs - 1) */
static void pset(poly*p, LL a){ p->d=0; p->c[0]=a; }
static int OVF=0; static double RL=0, RU=0; static char RLline[1<<16], RUline[1<<16];
static void pmul(poly*r, const poly*a, const poly*b){ poly t; t.d=a->d+b->d; for(int i=0;i<=t.d;i++) t.c[i]=0;
  for(int i=0;i<=a->d;i++) if(a->c[i]) for(int j=0;j<=b->d;j++){ t.c[i+j]+=a->c[i]*b->c[j]; } *r=t; }
static void padd(poly*r, const poly*a, LL sa, const poly*b, LL sb){ poly t; t.d=a->d>b->d?a->d:b->d;
  for(int i=0;i<=t.d;i++){ LL x=0; if(i<=a->d) x+=sa*a->c[i]; if(i<=b->d) x+=sb*b->c[i]; t.c[i]=x; } *r=t; }
static void plin(poly*r, const poly*a, LL c0){ /* r = (z + c0) * a */ poly t; t.d=a->d+1; for(int i=0;i<=t.d;i++) t.c[i]=0;
  for(int i=0;i<=a->d;i++){ t.c[i+1]+=a->c[i]; t.c[i]+=c0*a->c[i]; } *r=t; }
static poly P[MAXN],Q[MAXN],H[MAXN],W[MAXN],U[MAXN],Up[MAXN];
static int par[MAXN], order[MAXN], nch[MAXN]; static int ch[MAXN][MAXN];

int main(int argc, char**argv){
  int verbose = argc>1 && !strcmp(argv[1],"v");
  static char line[1<<16]; ll cnt=0, outside=0, nonuni=0, sanity=0, ties=0; int minpk=999, maxpk=-1; char minline[1<<16]="", maxline[1<<16]="";
  static int hist[MAXN]; memset(hist,0,sizeof hist);
  while(fgets(line,sizeof line,stdin)){
    if(!parse_s6(line)) continue; cnt++;
    int head=0,tail=0; order[tail++]=0; par[0]=-1;
    for(int v=0;v<n;v++) nch[v]=0;
    while(head<tail){ int v=order[head++]; for(int i=0;i<deg[v];i++){ int w=adj[v][i]; if(w!=par[v]){ par[w]=v; ch[v][nch[v]++]=w; order[tail++]=w; } } }
    for(int i=n-1;i>=0;i--){ int v=order[i]; poly E0,E1,E2,F1,t1,t2; pset(&E0,1); pset(&E1,0); pset(&E2,0); pset(&F1,0);
      for(int j=0;j<nch[v];j++){ int c=ch[v][j];
        pmul(&t1,&E2,&P[c]); pmul(&t2,&E1,&H[c]); padd(&E2,&t1,1,&t2,1);
        pmul(&t1,&E1,&P[c]); pmul(&t2,&E0,&H[c]); padd(&E1,&t1,1,&t2,1);
        pmul(&t1,&F1,&P[c]); pmul(&t2,&E0,&Q[c]); padd(&F1,&t1,1,&t2,1);
        pmul(&E0,&E0,&P[c]); }
      LL tau=2-deg[v];
      Q[v]=E0; plin(&t1,&E0,deg[v]); padd(&P[v],&t1,1,&F1,-1);
      padd(&H[v],&E0,tau,&E1,1);
      padd(&t1,&E0,tau*tau,&E1,2*tau); padd(&W[v],&t1,1,&E2,2); }
    pset(&U[0],1); pset(&Up[0],0);
    for(int i=0;i<n;i++){ int w=order[i]; int m=nch[w]; if(!m) continue;
      static poly preA[MAXN+1],preB[MAXN+1],sufA[MAXN+1],sufB[MAXN+1]; static poly R,T,a,b; poly t1,t2;
      pset(&preA[0],1); pset(&preB[0],0);
      for(int j=0;j<m;j++){ int c=ch[w][j]; pmul(&preA[j+1],&preA[j],&P[c]); pmul(&t1,&preA[j],&Q[c]); pmul(&t2,&preB[j],&P[c]); padd(&preB[j+1],&t1,1,&t2,1); }
      pset(&sufA[m],1); pset(&sufB[m],0);
      for(int j=m-1;j>=0;j--){ int c=ch[w][j]; pmul(&sufA[j],&sufA[j+1],&P[c]); pmul(&t1,&sufA[j+1],&Q[c]); pmul(&t2,&sufB[j+1],&P[c]); padd(&sufB[j],&t1,1,&t2,1); }
      for(int j=0;j<m;j++){ int c=ch[w][j];
        pmul(&R,&preA[j],&sufA[j+1]); pmul(&a,&preA[j],&sufB[j+1]); pmul(&b,&preB[j],&sufA[j+1]); padd(&T,&a,1,&b,1);
        pmul(&a,&U[w],&R); plin(&b,&a,deg[w]);           /* (z+deg w) U_w R */
        pmul(&a,&Up[w],&R); padd(&b,&b,1,&a,-1);          /* - U'_w R */
        pmul(&a,&U[w],&T); padd(&U[c],&b,1,&a,-1);        /* - U_w T */
        pmul(&Up[c],&U[w],&R); } }
    static poly S; pset(&S,0); for(int v=0;v<n;v++){ poly t; pmul(&t,&U[v],&W[v]); padd(&S,&S,1,&t,1); }
    static poly r; padd(&r,&P[0],n-1,&S,-1);
    static LL c[MAXN+2]; for(int i=0;i<=n+1;i++) c[i]=(i<=r.d? r.c[i]:0);
    if(fabsl(c[n]-(n-1))>1e-6L*n || fabsl(c[0]+4)>1e-3L*fabsl(c[n/2]) ){ sanity++; if(sanity<=3) fprintf(stderr,"SANITY fail %s",line); }
    static LL dk[MAXN]; for(int k=0;k<=n-2;k++){ LL x=c[n-k]; dk[k]= fabsl(x); }
    if(verbose){ printf("%.60s",line); for(int k=0;k<=n-2;k++){ printf(" %.12Le",dk[k]);} printf("\n"); }
    LL mx=-1; int lo=-1,hi=-1; for(int k=0;k<=n-2;k++){ if(dk[k]>mx){ mx=dk[k]; lo=k; hi=k; } else if(dk[k]==mx) hi=k; }
    if(lo!=hi) ties++;
    /* unimodality check */
    int k=0; while(k<n-2 && dk[k+1]>=dk[k]) k++; while(k<n-2 && dk[k+1]<=dk[k]) k++; if(k!=n-2) nonuni++;
    int blo=n/2, bhi=(int)ceil(n - n/sqrt(5.0));
    if(lo<blo || hi>bhi){ outside++; if(outside<=10) printf("OUTSIDE peak %d..%d bounds %d..%d %s",lo,hi,blo,bhi,line); }
    hist[hi]++;
    { double rl = (blo>=1)? (double)dk[blo-1]/(double)dk[blo] : 0, ru = (bhi+1<=n-2)? (double)dk[bhi+1]/(double)dk[bhi] : 0;
      if(rl>RL){ RL=rl; strcpy(RLline,line); RLline[strcspn(RLline,"\n")]=0; RLline[80]=0; }
      if(ru>RU){ RU=ru; strcpy(RUline,line); RUline[strcspn(RUline,"\n")]=0; RUline[80]=0; } }
    if(lo<minpk){ minpk=lo; strcpy(minline,line); minline[strcspn(minline,"\n")]=0; }
    if(hi>maxpk){ maxpk=hi; strcpy(maxline,line); maxline[strcspn(maxline,"\n")]=0; }
  }
  printf("ovf %d n=%d trees %lld outside %lld nonunimodal %lld sanityfail %lld ties %lld | bounds %d..%d | smallest peak %d (%s) largest peak %d (%s) | hist(largest argmax):",
    OVF,n,cnt,outside,nonuni,sanity,ties,n/2,(int)ceil(n-n/sqrt(5.0)),minpk,minline,maxpk,maxline);
  for(int k=0;k<MAXN;k++) if(hist[k]) printf(" %d:%d",k,hist[k]); printf(" | max d[lo-1]/d[lo] %.6f at %s | max d[hi+1]/d[hi] %.6f at %s\n",RL,RLline,RU,RUline);
}
