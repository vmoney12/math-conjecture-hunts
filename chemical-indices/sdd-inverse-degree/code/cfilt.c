// read graph6 lines on stdin; for each, T = sum_v L/d_v (L = lcm(1..n-1)).
// args: num den  -> counts graphs with T*den > num (i.e. C < B), prints ties T*den == num as "EQ g6"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef __int128 i128;
static long long gcdl(long long a,long long b){while(b){long long t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  long long num=atoll(argv[1]), den=atoll(argv[2]);
  char line[4096]; long long below=0,eq=0,tot=0;
  while(fgets(line,sizeof line,stdin)){
    int len=strlen(line); while(len&&(line[len-1]=='\n'||line[len-1]=='\r')) line[--len]=0;
    int n=line[0]-63; int deg[64]={0}; int bit=0; const char*p=line+1;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int byte=bit/6,off=5-bit%6; if((p[byte]-63)>>off&1){deg[i]++;deg[j]++;} bit++;}
    long long L=1; for(int d=2;d<n;d++) L=L/gcdl(L,d)*d;
    long long T=0; for(int v=0;v<n;v++) T+=L/deg[v];
    // condition uses L from the caller's convention: caller passes num,den for threshold on T/L
    i128 lhs=(i128)T*den, rhs=(i128)num*L; tot++;
    if(lhs>rhs) below++; else if(lhs==rhs){eq++; printf("EQ %s\n",line);}
  }
  printf("TOTAL %lld BELOW %lld EQUAL %lld\n",tot,below,eq);
}
