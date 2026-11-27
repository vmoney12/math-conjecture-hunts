// print all words w (not in F) such that no pair {x,y} of F makes (x,y,w) bad. usage: nbhd n Ffile [maxbad]
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){ int n=atoi(argv[1]); int maxbad=argc>3?atoi(argv[3]):0; int N=1; for(int i=0;i<n;i++)N*=3;
  uint16_t *M0=calloc(N,2),*M1=calloc(N,2),*M2=calloc(N,2); int *cnt=calloc(N,4); char *inF=calloc(N,1);
  for(int w=0;w<N;w++){int t=w;for(int i=0;i<n;i++){int d=t%3;t/=3;if(d==0)M0[w]|=1<<i;else if(d==1)M1[w]|=1<<i;else M2[w]|=1<<i;}}
  int F[4096],K=0; char buf[64]; FILE*f=fopen(argv[2],"r"); while(fscanf(f,"%63s",buf)==1){int w=0,p=1;for(int j=0;j<n;j++){w+=(buf[j]-'0')*p;p*=3;} F[K++]=w; inF[w]=1;} fclose(f);
  for(int i=0;i<K;i++)for(int j=i+1;j<K;j++){int x=F[i],y=F[j]; uint16_t a0=(M1[x]&M2[y])|(M2[x]&M1[y]),a1=(M0[x]&M2[y])|(M2[x]&M0[y]),a2=(M0[x]&M1[y])|(M1[x]&M0[y]);
    for(int w=0;w<N;w++) cnt[w]+=(((M0[w]&a0)|(M1[w]&a1)|(M2[w]&a2))==0);}
  long np=0; for(int w=0;w<N;w++) if(!inF[w] && cnt[w]<=maxbad){ np++; int t=w; for(int j=0;j<n;j++){putchar('0'+t%3);t/=3;} putchar('\n'); }
  fprintf(stderr,"fixed %d, pool %ld\n",K,np); return 0; }
