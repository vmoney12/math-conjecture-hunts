// (pert6: level types up to 5 vertices; window types = first NT of the list, base types = first NB.)
// Two changed windows on a balanced periodic cycle blow-up: window A at levels 0..WA-1, window B at levels m+off..m+off+WB-1 (m = floor(L/2)).
// Lengths L0, L0+S, L0+2S (S multiple of 2*PER keeps the alignment). Prints windows whose Mo is the same odd value < LIM at all three lengths.
#include <stdio.h>
#include <stdlib.h>
int TW[16],TS[16],NT=0; const char*NM[16];
long T[600];
long mo_of(int L,int*w,int*s){ for(int h=0;h<L;h++){ long t=s[h]; for(int j=0;j<L;j++){int d=abs(h-j); if(L-d<d)d=L-d; t+=(long)w[j]*d;} T[h]=t; }
 long mo=0; for(int h=0;h<L;h++){int g=(h+1)%L; mo+=(long)w[h]*w[g]*labs(T[h]-T[g]);} return mo; }
int balanced(int L,int*w,int*s){ mo_of(L,w,s); for(int h=1;h<L;h++) if(T[h]!=T[0]) return 0; return 1; }
int main(int argc,char**argv){ int PER=atoi(argv[1]),WA=atoi(argv[2]),WB=atoi(argv[3]),L0=atoi(argv[4]),S=atoi(argv[5]),LIM=atoi(argv[6]),OFF=atoi(argv[7]);
 const char* nm[]={"1","K2","2K1","K3","3K1","K4","C4","2K2","4K1","K5","C5","5K1"}; int tw[]={1,2,2,3,3,4,4,4,4,5,5,5}, ts[]={0,1,2,2,4,3,4,5,6,4,6,8}; NT=atoi(argv[8]); int NB=atoi(argv[9]); for(int i=0;i<NT;i++){TW[i]=tw[i];TS[i]=ts[i];NM[i]=nm[i];}
 int base[8]={0}; long found=0, tested=0;
 for(;;){ int Ls[3]={L0,L0+S,L0+2*S}; int w[600],s[600]; int ok=1;
  for(int li=0;li<3&&ok;li++){int L=Ls[li]; for(int h=0;h<L;h++){w[h]=TW[base[h%PER]];s[h]=TS[base[h%PER]];} if(L%PER||!balanced(L,w,s)) ok=0;}
  if(ok){
   for(int off=-OFF;off<=OFF;off++){
    int ia[8]={0},ib[8]={0};
    for(;;){ // enumerate window contents
      long m0=-1; int good=1;
      for(int li=0;li<3&&good;li++){int L=Ls[li]; int m=L/2; for(int h=0;h<L;h++){w[h]=TW[base[h%PER]];s[h]=TS[base[h%PER]];}
        for(int k=0;k<WA;k++){w[k]=TW[ia[k]];s[k]=TS[ia[k]];}
        for(int k=0;k<WB;k++){int p=(m+off+k+L)%L; w[p]=TW[ib[k]];s[p]=TS[ib[k]];}
        long mm=mo_of(L,w,s); tested++; if(li==0){m0=mm; if(!(mm&1)||mm>=LIM) good=0;} else if(mm!=m0) good=0; }
      if(good){ found++; printf("Mo=%ld PER=%d base",m0,PER); for(int q=0;q<PER;q++) printf(" %s",NM[base[q]]); printf(" | A"); for(int k=0;k<WA;k++) printf(" %s",NM[ia[k]]);
        printf(" | B@m%+d",off); for(int k=0;k<WB;k++) printf(" %s",NM[ib[k]]); printf(" | L0=%d\n",L0); fflush(stdout);}
      int i=0; while(i<WA && ++ia[i]==NT){ia[i]=0;i++;} if(i<WA) continue;
      i=0; while(i<WB && ++ib[i]==NT){ib[i]=0;i++;} if(i==WB) break; }
   } }
  int i=0; while(i<PER && ++base[i]==NB){base[i]=0;i++;} if(i==PER) break; }
 fprintf(stderr,"done PER=%d WA=%d WB=%d L0=%d tested=%ld found=%ld\n",PER,WA,WB,L0,tested,found); return 0; }
