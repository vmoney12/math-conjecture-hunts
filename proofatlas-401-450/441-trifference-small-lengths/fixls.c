// Max trifferent subset of a given pool via tabu LS. Reads pool words (strings) from stdin.
// usage: subls seed iters startk < pool ; prints best size and the subset
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static int N,n; static uint32_t *M0,*M1,*M2; static int32_t *B; static int *inC; static int C[100000],K; static long *tabu;
static uint64_t rs; static inline uint64_t rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static void pairpass(int x,int y,int d){ uint32_t a0=(M1[x]&M2[y])|(M2[x]&M1[y]),a1=(M0[x]&M2[y])|(M2[x]&M0[y]),a2=(M0[x]&M1[y])|(M1[x]&M0[y]);
 for(int w=0;w<N;w++) B[w]+=d*(((M0[w]&a0)|(M1[w]&a1)|(M2[w]&a2))==0); B[x]-=d;B[y]-=d;}
static void addw(int w){for(int i=0;i<K;i++)pairpass(w,C[i],1); inC[w]=K; C[K++]=w;}
static void remw(int w){int p=inC[w]; C[p]=C[--K]; inC[C[p]]=p; inC[w]=-1; for(int i=0;i<K;i++)pairpass(w,C[i],-1);}
static long tot(void){long s=0;for(int i=0;i<K;i++)s+=B[C[i]];return s/3;}
char words[200000][40];
static char fixedw[200000];
int main(int argc,char**argv){ rs=strtoull(argv[1],0,10)*2654435761ULL+7; long iters=atol(argv[2]); int k0=atoi(argv[3]);
  N=0; int nf=0; FILE*ff=fopen(argv[4],"r"); while(fscanf(ff,"%39s",words[N])==1){fixedw[N]=1;N++;nf++;} fclose(ff);
  while(N<200000 && scanf("%39s",words[N])==1) N++; n=strlen(words[0]);
  M0=calloc(N,4);M1=calloc(N,4);M2=calloc(N,4);B=calloc(N,4);inC=malloc(N*4);tabu=calloc(N,8);
  for(int w=0;w<N;w++){inC[w]=-1; for(int i=0;i<n;i++){char c=words[w][i]; if(c=='0')M0[w]|=1u<<i; else if(c=='1')M1[w]|=1u<<i; else M2[w]|=1u<<i;}}
  int best=0; int bestset[100000]; long it=0; int target=k0; for(int w=0;w<nf;w++) addw(w);
  while(K<k0){int b=1<<30,cnt=0,pick=-1; for(int w=0;w<N;w++) if(inC[w]<0){ if(B[w]<b){b=B[w];cnt=1;pick=w;} else if(B[w]==b){cnt++; if(rnd()%cnt==0)pick=w;}} if(pick<0)break; addw(pick);}
  while(it<iters){ long t=tot();
    if(t==0){ if(K>best){best=K; memcpy(bestset,C,sizeof(int)*K);} int b=1<<30,cnt=0,pick=-1; for(int w=0;w<N;w++) if(inC[w]<0){ if(B[w]<b){b=B[w];cnt=1;pick=w;} else if(B[w]==b){cnt++; if(rnd()%cnt==0)pick=w;}} if(pick<0)break; addw(pick); continue;}
    int cand[100000],nc=0,mx=0; for(int i=0;i<K;i++){int x=C[i]; if(!fixedw[x]&&B[x]>0&&tabu[x]<=it){ if(B[x]>mx){mx=B[x];nc=0;} if(B[x]==mx)cand[nc++]=x;}}
    int x; if(nc==0||rnd()%10==0){ nc=0; for(int i=0;i<K;i++) if(!fixedw[C[i]]&&B[C[i]]>0) cand[nc++]=C[i]; } x=cand[rnd()%nc];
    remw(x); tabu[x]=it+7+rnd()%5;
    int b=1<<30,cnt=0,pick=-1; for(int w=0;w<N;w++) if(inC[w]<0&&tabu[w]<=it&&w!=x){ if(B[w]<b){b=B[w];cnt=1;pick=w;} else if(B[w]==b){cnt++; if(rnd()%cnt==0)pick=w;}}
    if(pick<0) pick=x; addw(pick); tabu[pick]=it+2; it++; }
  printf("BEST %d\n",best); for(int i=0;i<best;i++) printf("%s\n",words[bestset[i]]);
  return 0;}
