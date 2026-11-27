// Local search for large trifferent codes over {0,1,2}^n.
// usage: ls n k0 seed maxiters [tabu]
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
static int n, N;
static uint16_t *M0,*M1,*M2;
static int32_t *B;      // bad-pair counts for each word
static int *inC;        // position in C or -1
static int C[4096], K;
static long *tabuUntil;
static uint64_t rs;
static inline uint64_t rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline int badtrip(int x,int y,int w){
  uint16_t a0=(M1[x]&M2[y])|(M2[x]&M1[y]);
  uint16_t a1=(M0[x]&M2[y])|(M2[x]&M0[y]);
  uint16_t a2=(M0[x]&M1[y])|(M1[x]&M0[y]);
  return ((M0[w]&a0)|(M1[w]&a1)|(M2[w]&a2))==0;
}
// add delta to B[w] for all w for which (x,y,w) is bad (w != x,y)
static void pairpass(int x,int y,int delta){
  uint16_t a0=(M1[x]&M2[y])|(M2[x]&M1[y]);
  uint16_t a1=(M0[x]&M2[y])|(M2[x]&M0[y]);
  uint16_t a2=(M0[x]&M1[y])|(M1[x]&M0[y]);
  for(int w=0;w<N;w++){
    int bad=((M0[w]&a0)|(M1[w]&a1)|(M2[w]&a2))==0;
    B[w]+=delta*bad;
  }
  B[x]-=delta; B[y]-=delta; // degenerate
}
static void addw(int w){ for(int i=0;i<K;i++) pairpass(w,C[i],+1); inC[w]=K; C[K++]=w; }
static void remw(int w){ int p=inC[w]; C[p]=C[--K]; inC[C[p]]=p; inC[w]=-1; for(int i=0;i<K;i++) pairpass(w,C[i],-1); }
static long totalbad(void){ long s=0; for(int i=0;i<K;i++) s+=B[C[i]]; return s/3; }
int main(int argc,char**argv){
  n=atoi(argv[1]); int k0=atoi(argv[2]); rs=strtoull(argv[3],0,10)*2654435761ULL+12345; long maxit=atol(argv[4]);
  int tt = argc>5?atoi(argv[5]):7;
  N=1; for(int i=0;i<n;i++) N*=3;
  M0=calloc(N,2);M1=calloc(N,2);M2=calloc(N,2);B=calloc(N,4);inC=malloc(N*sizeof(int));tabuUntil=calloc(N,sizeof(long));
  for(int w=0;w<N;w++){ int t=w; for(int i=0;i<n;i++){ int d=t%3; t/=3; if(d==0)M0[w]|=1<<i; else if(d==1)M1[w]|=1<<i; else M2[w]|=1<<i;} inC[w]=-1; }
  K=0;
  if(argc>6){ FILE*f=fopen(argv[6],"r"); char buf[64];
    while(fscanf(f,"%63s",buf)==1){ int w=0,p=1; for(int j=0;j<n;j++){ w+=(buf[j]-'0')*p; p*=3;} addw(w);} fclose(f);
    fprintf(stderr,"loaded %d words\n",K); }
  // greedy start
  while(K<k0){ int best=1<<30, cnt=0, pick=-1;
    for(int w=0;w<N;w++) if(inC[w]<0){ if(B[w]<best){best=B[w];cnt=1;pick=w;} else if(B[w]==best){ cnt++; if(rnd()%cnt==0) pick=w; } }
    addw(pick); }
  int target=k0; long it=0; long bestbad=totalbad();
  fprintf(stderr,"start k=%d bad=%ld\n",K,bestbad);
  while(it<maxit){
    long tb=totalbad();
    if(tb==0){
      printf("FOUND n=%d k=%d it=%ld\n",n,K,it);
      for(int i=0;i<K;i++){ int t=C[i]; for(int j=0;j<n;j++){ putchar('0'+t%3); t/=3;} putchar('\n'); }
      fflush(stdout);
      // try to grow
      int best=1<<30,cnt=0,pick=-1;
      for(int w=0;w<N;w++) if(inC[w]<0){ if(B[w]<best){best=B[w];cnt=1;pick=w;} else if(B[w]==best){cnt++; if(rnd()%cnt==0) pick=w;} }
      addw(pick); target=K; continue;
    }
    // choose a conflicted member: random among members with B>0, biased to max
    int cand[4096],nc=0,mx=0;
    for(int i=0;i<K;i++){ int x=C[i]; if(B[x]>0 && tabuUntil[x]<=it){ if(B[x]>mx){mx=B[x];nc=0;} if(B[x]==mx) cand[nc++]=x; } }
    int x;
    if(nc==0 || rnd()%10==0){ // random conflicted
      int c2[4096],n2=0; for(int i=0;i<K;i++) if(B[C[i]]>0) c2[n2++]=C[i]; x=c2[rnd()%n2]; }
    else x=cand[rnd()%nc];
    remw(x); tabuUntil[x]=it+tt+(rnd()%5);
    int best=1<<30,cnt=0,pick=-1;
    for(int w=0;w<N;w++) if(inC[w]<0 && tabuUntil[w]<=it && w!=x){ if(B[w]<best){best=B[w];cnt=1;pick=w;} else if(B[w]==best){cnt++; if(rnd()%cnt==0) pick=w;} }
    addw(pick); tabuUntil[pick]=it+2;
    it++;
    if(it%2000==0) fprintf(stderr,"it=%ld k=%d bad=%ld\n",it,K,totalbad());
  }
  return 0;
}
