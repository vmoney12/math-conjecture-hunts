// TxGraffiti Conjecture 4: mu*(G) <= H(G), mu* = min size of a maximal matching, H = sum 2/(d(u)+d(v)).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
int n,me,eu[256],ev[256],deg[64]; u64 nb[64];
int best;
// free = bitmask of unmatched vertices; a matching is maximal iff free is independent.
void rec(u64 fr,int size){
  if(size>=best)return;
  // find an edge with both ends free
  int u=-1;
  for(u64 F=fr;F;F&=F-1){int x=__builtin_ctzll(F); if(nb[x]&fr){u=x;break;}}
  if(u<0){best=size;return;}
  // some edge covering u or a free neighbour v of u must be in M... branch: u gets matched to a free nbr, OR u stays unmatched forever -> then all its free nbrs must be matched.
  // Branch 1: match u with each free neighbour
  for(u64 F=nb[u]&fr;F;F&=F-1){int v=__builtin_ctzll(F); rec(fr&~(1ULL<<u)&~(1ULL<<v),size+1);}
  // Branch 2: u never matched: remove u from consideration, but its free nbrs must get matched to others. Encode: mark u as 'dead-unmatched' -> its free nbrs must leave fr.
  // implement by forcing: pick a free nbr w of u (exists); w must be matched to some free vertex other than u.
  u64 req=nb[u]&fr; // all must be matched (not to u)
  // recursive helper: handle requirement list
  extern void force(u64 fr,u64 dead,u64 req,int size);
  force(fr&~(1ULL<<u),1ULL<<u,req,size);
}
// dead = vertices decided unmatched (stay out of fr but are 'free' for independence: any free vertex adjacent to a dead one must be matched)
void force(u64 fr,u64 dead,u64 req,int size){
  if(size>=best)return;
  req&=fr; // requirements satisfied once matched (removed from fr)
  if(req){int w=__builtin_ctzll(req);
    u64 cand=nb[w]&fr; if(!cand)return; // w cannot be matched -> infeasible
    for(u64 F=cand;F;F&=F-1){int x=__builtin_ctzll(F); force(fr&~(1ULL<<w)&~(1ULL<<x),dead,req,size+1);} 
    return;}
  // no pending requirement: pick an edge with both ends free (free = fr)
  int u=-1; for(u64 F=fr;F;F&=F-1){int x=__builtin_ctzll(F); if(nb[x]&fr){u=x;break;}}
  if(u<0){best=size;return;}
  for(u64 F=nb[u]&fr;F;F&=F-1){int v=__builtin_ctzll(F); force(fr&~(1ULL<<u)&~(1ULL<<v),dead,0,size+1);} 
  force(fr&~(1ULL<<u),dead|(1ULL<<u),nb[u]&fr,size);
}
int main(int argc,char**argv){char line[1024];long tot=0,viol=0;double minsl=1e9;char ming[256]="";int ma=0,mb=0;
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;n=line[0]-63;memset(nb,0,sizeof nb);memset(deg,0,sizeof deg);me=0;
  int idx=1,cur=0,k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==0){cur=line[idx++]-63;k=6;}int b=(cur>>(k-1))&1;k--;if(b){nb[i]|=1ULL<<j;nb[j]|=1ULL<<i;deg[i]++;deg[j]++;eu[me]=i;ev[me]=j;me++;}}
  if(n<2)continue;
  double H=0;for(int e=0;e<me;e++)H+=2.0/(deg[eu[e]]+deg[ev[e]]);
  best=n; rec((n==64)?~0ULL:((1ULL<<n)-1),0);
  double sl=H-best; tot++;
  if(sl<-1e-12){viol++; if(viol<=20)printf("VIOLATION %s n=%d mu*=%d H=%.10f\n",line,n,best,H);}
  if(sl<minsl){minsl=sl;strcpy(ming,line);ma=best;}
 }
 printf("graphs=%ld violations=%ld min slack H-mu*=%.10f (mu*=%d) at %s\n",tot,viol,minsl,ma,ming);}
