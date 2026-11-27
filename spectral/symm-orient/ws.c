// For each tournament (gentourng format) and each integer weight vector in a list,
// test whether W^{1/2} H W^{1/2} (H = H_{pi/3}) has symmetric spectrum.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <complex.h>
#include <math.h>
int k,nw; int W[2000000][12]; long long E3[2000000];
int main(int argc,char**argv){
  k=atoi(argv[1]); FILE*f=fopen(argv[2],"r"); int shard=atoi(argv[3]),nsh=atoi(argv[4]);
  nw=0; while(1){int ok=1; for(int i=0;i<k;i++) if(fscanf(f,"%d",&W[nw][i])!=1){ok=0;break;} if(!ok)break;
    long long e=0; for(int a=0;a<k;a++)for(int b=a+1;b<k;b++)for(int c=b+1;c<k;c++) e+=(long long)W[nw][a]*W[nw][b]*W[nw][c]; E3[nw]=e; nw++;}
  fclose(f); fprintf(stderr,"%d weight vectors\n",nw);
  char line[256]; long idx=-1; double complex om=cexp(I*M_PI/3);
  int adj[12][12]; int dt[300][3]; long long cnt=0,pass3=0;
  while(fgets(line,sizeof line,stdin)){
    idx++; if(idx%nsh!=shard) continue;
    int p=0; for(int i=0;i<k;i++)for(int j=i+1;j<k;j++){ if(line[p]=='1'){adj[i][j]=1;adj[j][i]=0;} else {adj[i][j]=0;adj[j][i]=1;} p++; }
    int nd=0; for(int a=0;a<k;a++)for(int b=a+1;b<k;b++)for(int c=b+1;c<k;c++){
      if((adj[a][b]&&adj[b][c]&&adj[c][a])||(adj[b][a]&&adj[c][b]&&adj[a][c])){dt[nd][0]=a;dt[nd][1]=b;dt[nd][2]=c;nd++;}}
    for(int t=0;t<nw;t++){
      int*w=W[t]; long long D=0; for(int q=0;q<nd;q++) D+=(long long)w[dt[q][0]]*w[dt[q][1]]*w[dt[q][2]];
      cnt++; if(3*D!=E3[t]) continue; pass3++;
      // numeric check of odd traces
      double complex M[12][12],M2[12][12],P[12][12],T[12][12]; double sw[12];
      double S=0; for(int i=0;i<k;i++){sw[i]=sqrt((double)w[i]); S+=w[i];}
      for(int i=0;i<k;i++)for(int j=0;j<k;j++){ double complex h= (i==j)?0:(adj[i][j]?om:conj(om)); M[i][j]=sw[i]*sw[j]*h/S; }
      for(int i=0;i<k;i++)for(int j=0;j<k;j++){double complex s=0; for(int l=0;l<k;l++) s+=M[i][l]*M[l][j]; M2[i][j]=s;}
      for(int i=0;i<k;i++)for(int j=0;j<k;j++){double complex s=0; for(int l=0;l<k;l++) s+=M[i][l]*M2[l][j]; P[i][j]=s;}
      int ok=1; double mx=0;
      for(int jj=5;jj<=k;jj+=2){
        for(int i=0;i<k;i++)for(int j=0;j<k;j++){double complex s=0; for(int l=0;l<k;l++) s+=P[i][l]*M2[l][j]; T[i][j]=s;}
        memcpy(P,T,sizeof P); double tr=0; for(int i=0;i<k;i++) tr+=creal(P[i][i]); if(fabs(tr)>1e-10){ok=0;break;} if(fabs(tr)>mx)mx=fabs(tr);
      }
      if(ok){ printf("%ld %s",idx,line); for(int i=0;i<k;i++) printf("%d ",w[i]); printf("\n"); fflush(stdout);}
    }
  }
  fprintf(stderr,"checks %lld pass3 %lld\n",cnt,pass3);
}
