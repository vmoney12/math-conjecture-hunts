// For each k: over all graphical degree sequences with sum 2k, parts in [1,k],
// find the two smallest values of cost = sum d/(d+1). Prints min, argmin, second min, argmin2.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int k, seq[200], len; long double best1, best2; int b1[200],b1l,b2[200],b2l; long long cnt;
int graphical(){ // nonincreasing seq[0..len-1], sum even; Erdos-Gallai
  long long L=0;
  for(int r=1;r<=len;r++){ L+=seq[r-1]; long long R=(long long)r*(r-1); for(int i=r;i<len;i++) R+= seq[i]<r?seq[i]:r; if(L>R) return 0; }
  return 1;}
void rec(int rem,int maxp,long double c){
  if(rem==0){ if(!graphical()) return; cnt++;
    if(c<best1-1e-15L){best2=best1;memcpy(b2,b1,sizeof b1);b2l=b1l;best1=c;memcpy(b1,seq,sizeof(int)*len);b1l=len;}
    else if(c<best2-1e-15L && !(len==b1l && !memcmp(seq,b1,sizeof(int)*len))){best2=c;memcpy(b2,seq,sizeof(int)*len);b2l=len;}
    return;}
  // prune: remaining sum rem, each part contributes at least (rem as one part) ... cost of rest >= rem/(rem+1)*? keep simple
  for(int p=(rem<maxp?rem:maxp);p>=1;p--){ seq[len++]=p; rec(rem-p,p,c+(long double)p/(p+1)); len--; }
}
int main(int argc,char**argv){
  for(k=atoi(argv[1]);k<=atoi(argv[2]);k++){
    best1=best2=1e30L; len=0; cnt=0; rec(2*k,k,0);
    printf("k %d seqs %lld min %.15Lf [",k,cnt,best1); for(int i=0;i<b1l;i++)printf("%d%s",b1[i],i+1<b1l?",":"");
    printf("] second %.15Lf [",best2); for(int i=0;i<b2l;i++)printf("%d%s",b2[i],i+1<b2l?",":""); printf("] gap %.12Lf\n",best2-best1); fflush(stdout);
  }}
