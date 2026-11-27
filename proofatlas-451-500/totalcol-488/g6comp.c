// read graph6 lines (n<=62), write complement in graph6
#include <stdio.h>
#include <string.h>
int main(){ char s[4096]; while(fgets(s,sizeof s,stdin)){ int L=strlen(s); while(L&&(s[L-1]=='\n'||s[L-1]=='\r')) s[--L]=0;
  int n=s[0]-63; int nb=n*(n-1)/2; static int bits[2000]; int k=0;
  for(int i=1;i<L;i++){ int v=s[i]-63; for(int b=5;b>=0;b--) if(k<nb) bits[k++]=(v>>b)&1; }
  for(int i=0;i<nb;i++) bits[i]^=1;
  putchar(n+63); int nc=(nb+5)/6; for(int c=0;c<nc;c++){ int v=0; for(int b=0;b<6;b++){ int idx=c*6+b; v=(v<<1)|(idx<nb?bits[idx]:0);} putchar(v+63);} putchar('\n'); }
  return 0; }
