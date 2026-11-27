// read graph6 lines, print the coefficients of per(xI - A) (degree n down to 0), exact via Ryser + __int128
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
typedef __int128 i128;
static void pr128(i128 v){ char b[64]; int k=0; int neg=v<0; unsigned __int128 u= neg? -(unsigned __int128)v : (unsigned __int128)v; if(u==0){b[k++]='0';} while(u){b[k++]='0'+(int)(u%10); u/=10;} if(neg) putchar('-'); while(k) putchar(b[--k]); }
int main(){
  char line[4096]; int A[32][32];
  while(fgets(line,sizeof line,stdin)){
    int L=strlen(line); while(L&&(line[L-1]=='\n'||line[L-1]=='\r')) line[--L]=0; if(!L) continue;
    int n=line[0]-63, p=1, bit=5; memset(A,0,sizeof A);
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ int x=(line[p]-63)>>bit &1; if(x){A[i][j]=A[j][i]=1;} if(--bit<0){bit=5;p++;} }
    // rowsum[i] = (S contains i)*x - sum_{j in S} A[i][j]; iterate S by Gray code
    int inS[32]={0}; int cnt[32]={0}; int sz=0;
    i128 tot[33]; memset(tot,0,sizeof tot);
    unsigned long N=1UL<<n;
    for(unsigned long g=1; g<N; g++){
      int j=__builtin_ctzl(g); // flip element j
      int d= inS[j]? -1:1; inS[j]^=1; sz+=d;
      for(int i=0;i<n;i++) cnt[i]+=d*A[i][j];
      // product over i of (inS[i]*x - cnt[i])
      i128 poly[33]; poly[0]=1; int deg=0;
      for(int i=0;i<n;i++){
        i128 b=-(i128)cnt[i];
        if(inS[i]){ poly[deg+1]=0; for(int t=deg+1;t>=1;t--) poly[t]=poly[t]*b+poly[t-1]; poly[0]*=b; deg++; }
        else { if(b==0){deg=-1;break;} for(int t=0;t<=deg;t++) poly[t]*=b; }
      }
      if(deg<0) continue;
      int sgn=(sz&1)?-1:1;
      for(int t=0;t<=deg;t++) tot[t]+= sgn*poly[t];
    }
    int sg=(n&1)?-1:1; // (-1)^n
    printf("%s",line);
    for(int t=n;t>=0;t--){ putchar(' '); pr128(sg*tot[t]); }
    putchar('\n');
  }
}
