// Balanced alternating cycle blow-ups with a local window of changed blobs.
// Blob types: (w, r) regular graph on w vertices with internal degree r; s = 2(w-1) - r.
// For each base pair and window, compute Mo at three cycle lengths in the base's residue class mod 4;
// record odd values that are the same at all three lengths.
#include <stdio.h>
#include <stdlib.h>
int TW[32],TR[32],NT=0; int WIN; 
long mo_of(int L,int*w,int*s){ static int T[200]; 
 for(int h=0;h<L;h++){ long t=s[h]; for(int j=0;j<L;j++){ int d=abs(h-j); if(L-d<d)d=L-d; t+=(long)w[j]*d; } T[h]=t; }
 long mo=0; for(int h=0;h<L;h++){ int g=(h+1)%L; mo+=(long)w[h]*w[g]*labs(T[h]-T[g]); } return mo; }
int main(int argc,char**argv){ int WMAXT=atoi(argv[1]); WIN=atoi(argv[2]); int LMAXP=atoi(argv[3]);
 for(int w=1;w<=WMAXT;w++) for(int r=0;r<w;r++) if((r*w)%2==0){TW[NT]=w;TR[NT]=r;NT++;}
 static long best[100000]; static char desc[100000][200]; for(int p=0;p<100000;p++) best[p]=-1;
 for(int cls=0;cls<4;cls++){ int Ls[3]; for(int i=0;i<3;i++) Ls[i]= 4*(5+i)+cls;
  for(int e=0;e<NT;e++) for(int o=0;o<NT;o++){
   int se=2*(TW[e]-1)-TR[e], so=2*(TW[o]-1)-TR[o];
   int bal = (e==o) || (cls==0 && se==so) || (cls==2 && se-so==TW[e]-TW[o]); if(!bal) continue;
   int idx[16]={0};
   for(;;){ long m[3]; int ok=1;
     for(int li=0;li<3&&ok;li++){ int L=Ls[li]; int w[200],s[200];
       for(int h=0;h<L;h++){ int t=(h%2==0)?e:o; w[h]=TW[t]; s[h]=2*(TW[t]-1)-TR[t]; }
       for(int k=0;k<WIN;k++){ int pos=(k - WIN/2 + L)%L; int t=idx[k]; w[pos]=TW[t]; s[pos]=2*(TW[t]-1)-TR[t]; }
       m[li]=mo_of(L,w,s); if(li>0 && m[li]!=m[0]) ok=0; }
     if(ok && (m[0]&1) && m[0]<LMAXP){ long n0=0; // n at the smallest length
       int L=Ls[0]; for(int h=0;h<L;h++){ int t=(h%2==0)?e:o; n0+=TW[t]; }
       for(int k=0;k<WIN;k++){ int pos=(k-WIN/2+L)%L; int t0=(pos%2==0)?e:o; n0+=TW[idx[k]]-TW[t0]; }
       if(best[m[0]]<0){ best[m[0]]=n0; int c=sprintf(desc[m[0]],"cls%d base(%d,%d)/(%d,%d) win",cls,TW[e],TR[e],TW[o],TR[o]);
         for(int k=0;k<WIN;k++) c+=sprintf(desc[m[0]]+c," (%d,%d)",TW[idx[k]],TR[idx[k]]); } }
     int i=0; while(i<WIN && ++idx[i]==NT){ idx[i]=0; i++; } if(i==WIN) break; }
  } }
 int cntodd=0; for(int p=1;p<LMAXP;p+=2) if(best[p]>=0){ cntodd++; printf("Mo=%d n@L0=%ld %s\n",p,best[p],desc[p]); }
 printf("odd values found below %d: %d\n",LMAXP,cntodd);
 printf("missing odd:"); for(int p=1;p<LMAXP;p+=2) if(best[p]<0) printf(" %d",p); printf("\n"); return 0; }
