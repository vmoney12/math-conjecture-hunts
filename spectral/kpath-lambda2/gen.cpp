// All k-path graphs on n vertices (with duplicates): start K_{k+1} on 0..k; each new vertex x joins the last bag minus one
// of its k older members (the newest member always stays). First drop fixed (bag symmetric). Output graph6.
#include <bits/stdc++.h>
using namespace std; int n,k; vector<vector<char>> A;
void out(){ string s; s+=char(63+n); int bits=0,cnt=0,cur=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){cur=(cur<<1)|A[i][j]; if(++cnt==6){s+=char(63+cur);cur=0;cnt=0;}}
  if(cnt){cur<<= (6-cnt); s+=char(63+cur);} puts(s.c_str());}
void rec(vector<int> bag,int x,bool first){ if(x==n){out();return;}
  for(int j=0;j<k;j++){ if(first&&j>0)break; vector<int> nb; for(int t=0;t<=k;t++) if(t!=j) nb.push_back(bag[t]);
    for(int v:nb){A[v][x]=A[x][v]=1;} nb.push_back(x); rec(nb,x+1,false); for(int t=0;t<k;t++){A[nb[t]][x]=A[x][nb[t]]=0;} } }
int main(int c,char**v){ n=atoi(v[1]); k=atoi(v[2]); A.assign(n,vector<char>(n,0)); vector<int> bag; for(int i=0;i<=k;i++){bag.push_back(i); for(int j=0;j<i;j++)A[i][j]=A[j][i]=1;}
  rec(bag,k+1,true); }
