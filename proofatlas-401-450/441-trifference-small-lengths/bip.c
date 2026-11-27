// Find words x (length n) whose bad-pair graph on code C is bipartite (x not in C).
// usage: bip Cfile seed iters_per_restart restarts
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 300
#define MAXP 50000
int N,n; char C[MAXN][40]; unsigned Cm[MAXN][3];
int P; int pa[MAXP],pb[MAXP]; unsigned T[MAXP][3];
static unsigned long long rs=88172645463325252ULL; unsigned long long rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
int x[40]; unsigned M[3];
int badl[MAXP],nb; int adjh[MAXN],adjn[2*MAXP],adjv[2*MAXP],na; int colr[MAXN],q[MAXN];
int cost(){ // returns defect (>=0); 1000 if x in C
  nb=0; for(int p=0;p<P;p++){ if(!((M[0]&T[p][0])|(M[1]&T[p][1])|(M[2]&T[p][2]))) badl[nb++]=p; }
  // check x in C: pair test won't catch; check directly
  for(int i=0;i<N;i++) if(Cm[i][0]==M[0]&&Cm[i][1]==M[1]) return 100000;
  for(int i=0;i<N;i++){adjh[i]=-1;colr[i]=-1;} na=0;
  for(int k=0;k<nb;k++){int p=badl[k],a=pa[p],b=pb[p]; adjv[na]=b;adjn[na]=adjh[a];adjh[a]=na++; adjv[na]=a;adjn[na]=adjh[b];adjh[b]=na++;}
  int def=0;
  for(int s=0;s<N;s++){ if(colr[s]>=0||adjh[s]<0) continue; int h=0,t=0; q[t++]=s; colr[s]=0;
    while(h<t){int u=q[h++]; for(int e=adjh[u];e>=0;e=adjn[e]){int v=adjv[e]; if(colr[v]<0){colr[v]=1-colr[u];q[t++]=v;} else if(colr[v]==colr[u]) def++;}}}
  return def/2;
}
void setM(){M[0]=M[1]=M[2]=0; for(int i=0;i<n;i++) M[x[i]]|=1u<<i;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); while(fscanf(f,"%39s",C[N])==1)N++; fclose(f); n=strlen(C[0]);
  rs^=atoll(argv[2])*2654435761ULL; long iters=atol(argv[3]); int restarts=atoi(argv[4]);
  for(int i=0;i<N;i++){Cm[i][0]=Cm[i][1]=Cm[i][2]=0; for(int k=0;k<n;k++) Cm[i][C[i][k]-'0']|=1u<<k;}
  for(int i=0;i<N;i++) for(int j=i+1;j<N;j++){ pa[P]=i;pb[P]=j; T[P][0]=T[P][1]=T[P][2]=0;
    for(int k=0;k<n;k++){int a=C[i][k]-'0',b=C[j][k]-'0'; if(a!=b){int t=3-a-b; T[P][t]|=1u<<k;}} P++; }
  for(int r=0;r<restarts;r++){
    for(int i=0;i<n;i++) x[i]=rnd()%3; setM(); int c=cost(); double Tm=2.0;
    for(long it=0;it<iters;it++){
      int i=rnd()%n, old=x[i]; x[i]=(old+1+rnd()%2)%3; setM(); int c2=cost();
      if(c2<=c || exp((c-c2)/Tm) > (rnd()%1000000)/1e6){ c=c2; } else { x[i]=old; setM(); }
      Tm*=0.9995; if(Tm<0.05)Tm=0.05;
      if(c==0){ setM(); cost(); // output x and its bad edges count, colouring
        printf("X "); for(int k=0;k<n;k++) putchar('0'+x[k]); printf(" bad %d col ",nb);
        for(int k=0;k<N;k++) putchar(colr[k]<0?'-':'0'+colr[k]); printf("\n"); fflush(stdout); break; }
    }
  }
  return 0;
}
