/* For every tree on n vertices (gentreeg -p parent arrays on stdin):
   domination number g, independence number b, EU, ESO=(x+y)sqrt(x^2+y^2), ESO2=(x^2+y^2)^{3/2}.
   Records min/max of EU by g, EU by b, ESO by g, ESO2 by g, with counts and one example. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MX 40
#define NI 4   /* index slots: 0 EU|g, 1 EU|b, 2 ESO|g, 3 ESO2|g */
static double mn[NI][MX], mxv[NI][MX]; static long cmn[NI][MX], cmx[NI][MX], tot[MX], totb[MX];
static char emn[NI][MX][200], emx[NI][MX][200];
static void upd(int s,int k,double v,const char*str){
  double e=1e-9*(1+fabs(v));
  if(v<mn[s][k]-e){mn[s][k]=v;cmn[s][k]=1;strcpy(emn[s][k],str);} else if(fabs(v-mn[s][k])<=e) cmn[s][k]++;
  if(v>mxv[s][k]+e){mxv[s][k]=v;cmx[s][k]=1;strcpy(emx[s][k],str);} else if(fabs(v-mxv[s][k])<=e) cmx[s][k]++;
}
int main(int argc,char**argv){
  int n=atoi(argv[1]); char line[400]; int par[MX+1],deg[MX+1];
  for(int s=0;s<NI;s++) for(int k=0;k<MX;k++){mn[s][k]=1e300;mxv[s][k]=-1e300;}
  const int INF=1000;
  while(fgets(line,sizeof line,stdin)){
    char*p=line; for(int i=1;i<=n;i++){par[i]=strtol(p,&p,10);}
    for(int i=1;i<=n;i++) deg[i]=0;
    for(int i=2;i<=n;i++){ if(par[i]<1||par[i]>=i){fprintf(stderr,"bad parent order\n");return 1;} deg[i]++;deg[par[i]]++;}
    double eu=0,eso=0,eso2=0;
    for(int i=2;i<=n;i++){double a=deg[i],b=deg[par[i]]; eu+=sqrt(a*a+a*b+b*b); double q=a*a+b*b; eso+=(a+b)*sqrt(q); eso2+=q*sqrt(q);}
    /* domination DP: A in set, B not in set dominated by a child, C not in set not dominated (parent must) */
    int A[MX+1],B[MX+1],C[MX+1],bestgain[MX+1],sumAB[MX+1],I1[MX+1],I0[MX+1];
    for(int i=1;i<=n;i++){A[i]=1;C[i]=0;sumAB[i]=0;bestgain[i]=INF;I1[i]=1;I0[i]=0;}
    for(int i=n;i>=1;i--){
      /* finalize i */
      B[i]=(bestgain[i]>=INF)?INF:sumAB[i]+bestgain[i];
      if(C[i]>INF)C[i]=INF;
      if(i>1){int q=par[i]; int ab=A[i]<B[i]?A[i]:B[i]; int m3=ab<C[i]?ab:C[i];
        A[q]+=m3; sumAB[q]+=ab; int gain=A[i]-ab; if(gain<bestgain[q])bestgain[q]=gain; C[q]+=B[i];
        I1[q]+=I0[i]; I0[q]+=(I1[i]>I0[i]?I1[i]:I0[i]);}
    }
    int g=A[1]<B[1]?A[1]:B[1]; int b=I1[1]>I0[1]?I1[1]:I0[1];
    line[strcspn(line,"\n")]=0;
    tot[g]++; totb[b]++;
    upd(0,g,eu,line); upd(1,b,eu,line); upd(2,g,eso,line); upd(3,g,eso2,line);
  }
  const char*nm[NI]={"EU|gamma","EU|beta","ESO|gamma","ESO2|gamma"};
  for(int s=0;s<NI;s++) for(int k=1;k<MX;k++){ long t=(s==1)?totb[k]:tot[k]; if(!t)continue;
    printf("n %d %s %d trees %ld min %.10f cmin %ld exmin [%s] max %.10f cmax %ld exmax [%s]\n",n,nm[s],k,t,mn[s][k],cmn[s][k],emn[s][k],mxv[s][k],cmx[s][k],emx[s][k]);}
  return 0;
}
