// Z0 (Hosoya) and Z1 (edge subsets with exactly one pair of adjacent edges) for trees in graph6 on stdin.
// weight of S = prod_v y^{C(deg_S v,2)} mod y^2; Z1 = coefficient of y.
#include <stdio.h>
#include <string.h>
typedef unsigned long long U;
int n, nb[64][64], dg[64], par[64], ord[64];
typedef struct{U a,b;} P; // a + b y
static P mul(P x,P y){P r={x.a*y.a, x.a*y.b+x.b*y.a}; return r;}
static P add(P x,P y){P r={x.a+y.a,x.b+y.b}; return r;}
static P sh(P x){P r={0,x.a}; return r;} // times y
int main(int argc,char**argv){
  char s[256]; long long cnt=0;
  // track top 4 Z1 values with graph6
  U top[6]={0}; char tg[6][64]; U top0[6]; 
  while(fgets(s,256,stdin)){
    int len=strlen(s); while(len&&(s[len-1]=='\n'))s[--len]=0;
    n=s[0]-63; memset(dg,0,sizeof dg); int k=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int b=1+k/6,bit=5-k%6; if((s[b]-63)>>bit&1){nb[i][dg[i]++]=j;nb[j][dg[j]++]=i;} k++;}
    // BFS order from 0
    int h=0,t=0; ord[t++]=0; par[0]=-1;
    while(h<t){int v=ord[h++]; for(int q=0;q<dg[v];q++){int w=nb[v][q]; if(w!=par[v]){par[w]=v; ord[t++]=w;}}}
    P f[64][3];
    for(int idx=n-1;idx>=0;idx--){int v=ord[idx]; P F0={1,0},F1={0,0},F2={0,0};
      for(int q=0;q<dg[v];q++){int c=nb[v][q]; if(c==par[v]) continue;
        P W0=add(add(f[c][0],f[c][1]),sh(f[c][2])); P W1=add(f[c][0],sh(f[c][1]));
        P n2=add(mul(F2,W0),mul(F1,W1)), n1=add(mul(F1,W0),mul(F0,W1)), n0=mul(F0,W0);
        F0=n0;F1=n1;F2=n2;}
      f[v][0]=F0;f[v][1]=F1;f[v][2]=F2;}
    P T=add(add(f[0][0],f[0][1]),sh(f[0][2]));
    cnt++;
    printf("%llu %llu\n",T.a,T.b);
    if(argc>1) fprintf(stderr,"%s %llu %llu\n",s,T.a,T.b);
  }
}
