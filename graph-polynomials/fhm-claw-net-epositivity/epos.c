// e-expansion of chromatic symmetric function via stable partitions.
// usage: epos INVFILE < graphs.g6 ; prints NEG lines for non-e-positive graphs, and a summary.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int U; typedef long long ll; typedef __int128 LL;
static int n,N; static int P[200][20], plen[200]; static ll Inv[200][200]; static int keyidx[1<<14];
static int prm[]={0,2,3,5,7,11,13,17,19,23,29,31,37,41,43};
static U adj[32]; static U blk[32]; static int nb; static ll cnt[200];
static ll fact[20];
static void rec(int i){
  if(i==n){ int key=1; for(int b=0;b<nb;b++) key*=prm[__builtin_popcount(blk[b])]; cnt[keyidx[key]]++; return; }
  for(int b=0;b<nb;b++) if(!(blk[b]&adj[i])){ blk[b]|=1u<<i; rec(i+1); blk[b]&=~(1u<<i); }
  blk[nb++]=1u<<i; rec(i+1); nb--; }
static int readg6(char *s){ int i,j,x=0; int m=s[0]-63; for(i=0;i<m;i++)adj[i]=0; char *p=s+1; int bit=6;
  for(j=1;j<m;j++)for(i=0;i<j;i++){ if(bit==6){x=(*p++)-63;bit=0;} if(x&(32>>bit)){adj[i]|=1u<<j;adj[j]|=1u<<i;} bit++; } return m; }
static void pr128(LL v){ char b[64]; int k=0; int neg=v<0; if(neg)v=-v; if(v==0)b[k++]='0'; while(v){b[k++]='0'+(int)(v%10); v/=10;} if(neg)putchar('-'); while(k)putchar(b[--k]); }
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); fscanf(f,"%d %d",&n,&N); char line[512]; fgets(line,512,f);
  for(int i=0;i<N;i++){ fgets(line,512,f); plen[i]=0; char*t=strtok(line," \n"); int key=1; while(t){P[i][plen[i]++]=atoi(t); key*=prm[atoi(t)]; t=strtok(NULL," \n");} keyidx[key]=i; }
  for(int i=0;i<N;i++)for(int j=0;j<N;j++) fscanf(f,"%lld",&Inv[i][j]); fclose(f);
  fact[0]=1; for(int i=1;i<20;i++)fact[i]=fact[i-1]*i;
  ll tot=0,neg=0,bad=0; LL mincoef=0; char ming[64]="";
  while(fgets(line,512,stdin)){ line[strcspn(line,"\r\n")]=0; if(!line[0])continue; if(readg6(line)!=n){bad++;continue;}
    memset(cnt,0,sizeof(cnt)); nb=0; rec(0);
    LL xm[200]; LL acyc=0;
    for(int m=0;m<N;m++){ int mult[20]={0}; for(int k=0;k<plen[m];k++) mult[P[m][k]]++; LL w=1; for(int s=1;s<=n;s++) w*=fact[mult[s]]; xm[m]=(LL)cnt[m]*w;
      int b=plen[m]; LL term=(LL)cnt[m]*fact[b]; if((n+b)&1) acyc-=term; else acyc+=term; }
    LL c[200], sum=0; int isneg=0; LL mn=0;
    for(int l=0;l<N;l++){ LL s=0; for(int m=0;m<N;m++) s+=xm[m]*(LL)Inv[m][l]; c[l]=s; sum+=s; if(s<0){isneg=1; if(s<mn)mn=s;} }
    if(sum!=acyc){ printf("CHECKFAIL %s\n",line); }
    tot++;
    if(isneg){ neg++; printf("NEG %s",line); for(int l=0;l<N;l++) if(c[l]<0){ printf(" e"); for(int k=0;k<plen[l];k++)printf("%d%s",P[l][k],k+1<plen[l]?",":""); printf(":"); pr128(c[l]); } printf("\n"); if(mn<mincoef){mincoef=mn; strcpy(ming,line);} }
    if(argc>2){ printf("DUMP %s",line); for(int l=0;l<N;l++) if(c[l]){ printf(" e"); for(int k=0;k<plen[l];k++)printf("%d%s",P[l][k],k+1<plen[l]?",":""); printf(":"); pr128(c[l]); } printf("\n"); }
  }
  printf("total %lld nonEpos %lld wrongsize %lld\n",tot,neg,bad); return 0; }
