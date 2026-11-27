// DFS pool generator with unit propagation: same output set as nbhdt (words w not in F such that no pair of F with w is non-separated).
// usage: nbhdd n Ffile
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n,P; static signed char *lit; static unsigned char *rem,*nxt; static int **L; static long np=0; static long lim=-1; static char word[40]; static int perm[40]; static char outw[40];
#define LIT(c,i) lit[(long)(c)*n+(i)]
#define REM(c,i) rem[(long)(c)*(n+1)+(i)]
#define NXT(c,i) nxt[(long)(c)*(n+1)+(i)]
static void dfs(int d,int na,const signed char*forced){
  if(d==n){ if(na==0){ for(int i=0;i<n;i++) outw[perm[i]]=word[i]; outw[n]=0; puts(outw); np++; if(lim>=0&&np>lim){ fflush(stdout); exit(0);} } return; }
  int *A=L[d],*B=L[d+1];
  for(int s=0;s<3;s++){ if(forced[d]>=0&&forced[d]!=s) continue;
    signed char fz[40]; memcpy(fz,forced,n); int nb=0,bad=0;
    for(int k=0;k<na;k++){ int c=A[k]; if(LIT(c,d)==s) continue; int r=REM(c,d+1);
      if(r==0){bad=1;break;}
      if(r==1){ int j=NXT(c,d+1); int t=LIT(c,j); if(fz[j]<0) fz[j]=t; else if(fz[j]!=t){bad=1;break;} }
      B[nb++]=c; }
    if(bad) continue; word[d]='0'+s; dfs(d+1,nb,fz); }
}
int main(int argc,char**argv){ n=atoi(argv[1]); if(argc>3) lim=atol(argv[3]); char buf[64]; static char F[8192][40]; int K=0; FILE*f=fopen(argv[2],"r");
  while(K<8192&&fscanf(f,"%63s",buf)==1){ strcpy(F[K],buf); K++; } fclose(f);
  { double wt[40]={0}; for(int a=0;a<K;a++) for(int b=a+1;b<K;b++){ int len=0; for(int i=0;i<n;i++) len+=F[a][i]!=F[b][i]; double w=1.0; for(int t=0;t<len;t++) w*=0.5;
      for(int i=0;i<n;i++) if(F[a][i]!=F[b][i]) wt[i]+=w; }
    for(int i=0;i<n;i++) perm[i]=i; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(wt[perm[j]]>wt[perm[i]]){int t=perm[i];perm[i]=perm[j];perm[j]=t;}
    if(getenv("NOPERM")) for(int i=0;i<n;i++) perm[i]=i;
    for(int a=0;a<K;a++){ char t[40]; for(int i=0;i<n;i++) t[i]=F[a][perm[i]]; t[n]=0; strcpy(F[a],t);} }
  P=K*(K-1)/2; lit=malloc((long)P*n); rem=malloc((long)P*(n+1)); nxt=malloc((long)P*(n+1)); int c=0;
  for(int a=0;a<K;a++) for(int b=a+1;b<K;b++){ for(int i=0;i<n;i++){ int x=F[a][i]-'0',y=F[b][i]-'0'; LIT(c,i)= x==y? -1 : 3-x-y; }
     REM(c,n)=0; NXT(c,n)=n; for(int i=n-1;i>=0;i--){ REM(c,i)=REM(c,i+1)+(LIT(c,i)>=0); NXT(c,i)= LIT(c,i)>=0? i : NXT(c,i+1); } c++; }
  L=malloc(sizeof(int*)*(n+1)); for(int d=0;d<=n;d++) L[d]=malloc(sizeof(int)*(P>0?P:1));
  signed char forced[40]; memset(forced,-1,sizeof forced); int na=0; int bad=0;
  for(int c2=0;c2<P;c2++){ L[0][na++]=c2; if(REM(c2,0)==0) bad=1; if(REM(c2,0)==1){int j=NXT(c2,0),t=LIT(c2,j); if(forced[j]<0)forced[j]=t; else if(forced[j]!=t) bad=1;} }
  if(!bad) dfs(0,na,forced);
  fprintf(stderr,"fixed %d, pool %ld\n",K,np); return 0; }
