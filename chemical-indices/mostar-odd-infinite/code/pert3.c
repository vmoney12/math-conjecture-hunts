// Periodic balanced cycle blow-ups (period PER, any blob sequence) with a changed window of WIN levels at L-WIN/2 .. .
// Lengths: L = L0 + step*i (i = 0,1,2), step = lcm(4, PER), all L0 in [24, 24+step) divisible by PER.
// Keeps windows whose Mo is the same odd value at all three lengths and < LIM; prints the smallest n found per value.
#include <stdio.h>
#include <stdlib.h>
int TW[16],TS[16],NT=0;
long T[400];
int balanced(int L,int*w,int*s){ for(int h=0;h<L;h++){ long t=s[h]; for(int j=0;j<L;j++){int d=abs(h-j); if(L-d<d)d=L-d; t+=(long)w[j]*d;} T[h]=t; } for(int h=1;h<L;h++) if(T[h]!=T[0]) return 0; return 1; }
long mo_of(int L,int*w,int*s){ for(int h=0;h<L;h++){ long t=s[h]; for(int j=0;j<L;j++){int d=abs(h-j); if(L-d<d)d=L-d; t+=(long)w[j]*d;} T[h]=t; }
 long mo=0; for(int h=0;h<L;h++){int g=(h+1)%L; mo+=(long)w[h]*w[g]*labs(T[h]-T[g]);} return mo; }
int gcd(int a,int b){return b?gcd(b,a%b):a;}
int main(int argc,char**argv){ int PER=atoi(argv[1]), WIN=atoi(argv[2]), WMX=atoi(argv[3]), LIM=atoi(argv[4]);
 for(int w=1;w<=WMX;w++) for(int r=0;r<w;r++) if((r*w)%2==0){TW[NT]=w;TS[NT]=2*(w-1)-r;NT++;}
 int step=4*PER/gcd(4,PER); static long best[2000]; static char desc[2000][300]; for(int i=0;i<2000;i++) best[i]=-1;
 int base[16]={0}; long nb=0;
 for(;;){ // enumerate base sequences of period PER
  for(int L0=24; L0<24+step; L0++){ if(L0%PER) continue; int Ls[3]={L0,L0+step,L0+2*step}; int w[400],s[400]; int ok=1;
   for(int li=0;li<3&&ok;li++){ int L=Ls[li]; for(int h=0;h<L;h++){w[h]=TW[base[h%PER]]; s[h]=TS[base[h%PER]];} if(!balanced(L,w,s)) ok=0; }
   if(!ok) continue; nb++;
   int idx[16]={0};
   for(;;){ long m0=-1; int good=1;
     for(int li=0;li<3&&good;li++){ int L=Ls[li]; for(int h=0;h<L;h++){w[h]=TW[base[h%PER]]; s[h]=TS[base[h%PER]];}
       for(int k=0;k<WIN;k++){int pos=(k-WIN/2+L)%L; w[pos]=TW[idx[k]]; s[pos]=TS[idx[k]];}
       long m=mo_of(L,w,s); if(li==0) m0=m; else if(m!=m0) good=0; }
     if(good && (m0&1) && m0<LIM){ int L=Ls[0]; long n=0; for(int h=0;h<L;h++) n+=TW[base[h%PER]]; for(int k=0;k<WIN;k++){int pos=(k-WIN/2+L)%L; n+=TW[idx[k]]-TW[base[pos%PER]];}
       if(best[m0]<0||n<best[m0]){ best[m0]=n; int c=sprintf(desc[m0],"L0=%d base",L); for(int q=0;q<PER;q++) c+=sprintf(desc[m0]+c," (%d,%d)",TW[base[q]],TS[base[q]]); c+=sprintf(desc[m0]+c," win"); for(int k=0;k<WIN;k++) c+=sprintf(desc[m0]+c," (%d,%d)",TW[idx[k]],TS[idx[k]]); } }
     int i=0; while(i<WIN && ++idx[i]==NT){idx[i]=0;i++;} if(i==WIN) break; }
  }
  int i=0; while(i<PER && ++base[i]==NT){base[i]=0;i++;} if(i==PER) break; }
 printf("balanced (base, class) pairs: %ld\n",nb);
 for(int p=1;p<LIM;p+=2) if(best[p]>=0) printf("Mo=%d n=%ld %s\n",p,best[p],desc[p]);
 return 0; }
