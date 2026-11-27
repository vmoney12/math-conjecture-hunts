// tiled version of nbhd: same output. usage: nbhdt n Ffile [maxbad]
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define CH 8192
int main(int argc,char**argv){ int n=atoi(argv[1]); int maxbad=argc>3?atoi(argv[3]):0; long N=1; for(int i=0;i<n;i++)N*=3;
  long F[4096]; int K=0; char buf[64]; FILE*f=fopen(argv[2],"r");
  uint32_t FM0[4096],FM1[4096],FM2[4096];
  while(fscanf(f,"%63s",buf)==1){long w=0,p=1; uint32_t m0=0,m1=0,m2=0; for(int j=0;j<n;j++){int d=buf[j]-'0'; w+=d*p;p*=3; if(d==0)m0|=1u<<j; else if(d==1)m1|=1u<<j; else m2|=1u<<j;} F[K]=w;FM0[K]=m0;FM1[K]=m1;FM2[K]=m2;K++;} fclose(f);
  long P=(long)K*(K-1)/2; uint32_t *A0=malloc(P*4),*A1=malloc(P*4),*A2=malloc(P*4); long q=0;
  for(int i=0;i<K;i++)for(int j=i+1;j<K;j++){A0[q]=(FM1[i]&FM2[j])|(FM2[i]&FM1[j]);A1[q]=(FM0[i]&FM2[j])|(FM2[i]&FM0[j]);A2[q]=(FM0[i]&FM1[j])|(FM1[i]&FM0[j]);q++;}
  static uint32_t M0[CH],M1[CH],M2[CH]; static uint32_t cnt[CH]; long np=0;
  int dig[32]={0}; uint32_t pw[32]; // current word digits
  for(long base=0;base<N;base+=CH){ long m=N-base<CH?N-base:CH;
    for(long t=0;t<m;t++){ uint32_t a=0,b=0,c=0; for(int j=0;j<n;j++){ if(dig[j]==0)a|=1u<<j; else if(dig[j]==1)b|=1u<<j; else c|=1u<<j;} M0[t]=a;M1[t]=b;M2[t]=c; cnt[t]=0;
      for(int j=0;j<n;j++){ if(++dig[j]<3)break; dig[j]=0; } }
    for(long p=0;p<P;p++){ uint32_t a0=A0[p],a1=A1[p],a2=A2[p];
      for(long t=0;t<m;t++) cnt[t]+=(((M0[t]&a0)|(M1[t]&a1)|(M2[t]&a2))==0); }
    for(long t=0;t<m;t++) if((long)cnt[t]<=maxbad){ long w=base+t; int inF=0; for(int i=0;i<K;i++) if(F[i]==w){inF=1;break;} if(inF)continue; np++;
       long s=w; for(int j=0;j<n;j++){putchar('0'+s%3);s/=3;} putchar('\n'); }
  }
  fprintf(stderr,"fixed %d, pool %ld\n",K,np); return 0; }
