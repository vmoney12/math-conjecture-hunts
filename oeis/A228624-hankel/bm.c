// Hankel determinants H_n = det(c_{i+j})_{1<=i,j<=n}, c_k = [k is a perfect k-th power: square (pw=2) or cube (pw=3)].
// Mode "direct": determinant of each H_n mod p by Gaussian elimination (O(n^3) each), for validation.
// Mode "bm": Berlekamp-Massey linear complexity profile of s_t = c_{t+2}; print n in [1,N] that are never a value L_k (claimed singular).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long long ll; typedef unsigned long long u64;
static ll P;
static ll pw(ll a, ll e){ ll r=1; a%=P; if(a<0)a+=P; while(e){ if(e&1) r=(__int128)r*a%P; a=(__int128)a*a%P; e>>=1;} return r; }
static int ispow(ll k,int d){ ll r=(ll)llround(pow((double)k,1.0/d)); for(ll t=r-2;t<=r+2;t++){ if(t<0) continue; ll v=1; for(int i=0;i<d;i++) v*=t; if(v==k) return 1;} return 0; }
int main(int argc,char**argv){ int d=atoi(argv[1]); int N=atoi(argv[2]); P=atoll(argv[3]); const char*mode=argv[4];
  int len=2*N-1; char *s=malloc(len); for(int t=0;t<len;t++) s[t]=ispow(t+2,d);
  if(!strcmp(mode,"direct")){ ll *A=malloc(sizeof(ll)*N*N);
    for(int n=1;n<=N;n++){ for(int i=0;i<n;i++) for(int j=0;j<n;j++) A[i*n+j]=s[i+j];
      ll det=1; for(int c=0;c<n;c++){ int piv=-1; for(int r=c;r<n;r++) if(A[r*n+c]){piv=r;break;} if(piv<0){det=0;break;}
        if(piv!=c){ for(int j=0;j<n;j++){ll t=A[c*n+j];A[c*n+j]=A[piv*n+j];A[piv*n+j]=t;} det=P-det; }
        det=(__int128)det*A[c*n+c]%P; ll inv=pw(A[c*n+c],P-2);
        for(int r=c+1;r<n;r++) if(A[r*n+c]){ ll f=(__int128)A[r*n+c]*inv%P; for(int j=c;j<n;j++){ A[r*n+j]=(A[r*n+j]-(__int128)f*A[c*n+j])%P; if(A[r*n+j]<0)A[r*n+j]+=P; } } }
      if(det==0) printf("direct zero n=%d\n",n); }
    return 0; }
  // BM
  ll *C=calloc(len+2,sizeof(ll)), *B=calloc(len+2,sizeof(ll)), *T=malloc((len+2)*sizeof(ll)); C[0]=1; B[0]=1; int L=0, m=1; ll b=1;
  char *att=calloc(N+2,1); att[0]=1;
  for(int k=0;k<len;k++){ ll dsc=s[k]; for(int i=1;i<=L;i++) if(C[i]) dsc=(dsc+(__int128)C[i]*s[k-i])%P;
    if(dsc==0){ m++; }
    else if(2*L<=k){ memcpy(T,C,(L+1)*sizeof(ll)); int oldL=L; ll coef=(__int128)dsc*pw(b,P-2)%P; for(int i=0;i+m<=len && i<=k; i++){ if(B[i]){ C[i+m]=(C[i+m]-(__int128)coef*B[i])%P; if(C[i+m]<0) C[i+m]+=P; } }
      L=k+1-L; memcpy(B,T,(oldL+1)*sizeof(ll)); for(int i=oldL+1;i<=len;i++) B[i]=0; b=dsc; m=1; }
    else { ll coef=(__int128)dsc*pw(b,P-2)%P; for(int i=0;i+m<=len && i<=k;i++){ if(B[i]){ C[i+m]=(C[i+m]-(__int128)coef*B[i])%P; if(C[i+m]<0) C[i+m]+=P; } } m++; }
    if(L<=N) att[L]=1; }
  int cnt=0; for(int n=1;n<=N;n++) if(!att[n]){ cnt++; if(cnt<=100000) printf("bm-singular n=%d\n",n); }
  printf("d=%d N=%d p=%lld: %d n in [1,N] claimed singular; final L=%d\n",d,N,P,cnt,L);
}
