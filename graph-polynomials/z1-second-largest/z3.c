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
  enum{K=5}; U tv[K]={0}; long long tc[K]={0}; char tg[K][64]; U mz0=0;
  while(fgets(s,256,stdin)){
    int len=strlen(s); while(len&&(s[len-1]=='\n'))s[--len]=0;
    { int p[64]; n=0; char*q=s; int x,o; while(sscanf(q,"%d%n",&x,&o)==1){p[n++]=x; q+=o;}
      memset(dg,0,sizeof dg); for(int i=1;i<n;i++){int a=i,b=p[i]-1; nb[a][dg[a]++]=b; nb[b][dg[b]++]=a;} }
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
    if(T.a>mz0) mz0=T.a;
    // insert into top list of distinct Z1 values
    int pos=-1; for(int i=0;i<K;i++){ if(tv[i]==T.b){tc[i]++; pos=-2; break;} }
    if(pos==-1){ for(int i=0;i<K;i++) if(T.b>tv[i]){pos=i;break;}
      if(pos>=0){ for(int i=K-1;i>pos;i--){tv[i]=tv[i-1];tc[i]=tc[i-1];strcpy(tg[i],tg[i-1]);} tv[pos]=T.b; tc[pos]=1; strcpy(tg[pos],s);} }
  }
  printf("n=%d trees=%lld maxZ0=%llu\n",n,cnt,mz0);
  for(int i=0;i<K;i++) printf("  Z1=%llu count=%lld e.g. %s\n",tv[i],tc[i],tg[i]);
}
