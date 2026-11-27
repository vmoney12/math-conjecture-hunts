// max (lambda1+lambda_n)/n over triangle-free circulants C_n(S), S symmetric, via DFS over reps 1..n/2 keeping S sum-free
#include <bits/stdc++.h>
using namespace std;
int n,h; vector<int> inS; vector<int> reps; double best; vector<int> bestS; vector<vector<double>> C;
bool okAdd(int s){ // adding s and -s keeps sum-free: need no a,b in S' with a+b in S' (mod n)
  vector<int> T; for(int x=1;x<n;x++) if(inS[x]) T.push_back(x);
  auto in=[&](int x){x%=n; if(x<0)x+=n; return x==s||x==(n-s)%n||inS[x];};
  vector<int> U=T; U.push_back(s); if((n-s)%n!=s) U.push_back(n-s);
  for(int a:U) for(int b:U){ if(in(a+b)) return false; }
  return true;
}
void eval(){ int d=0; for(int x=1;x<n;x++) d+=inS[x]; if(!d) return;
  double mn=1e9; for(int j=1;j<n;j++){double v=0; for(int x=1;x<n;x++) if(inS[x]) v+=C[j][x]; mn=min(mn,v);}
  double r=(d+mn)/n; if(r>best+1e-12){best=r; bestS.clear(); for(int x=1;x<=n/2;x++) if(inS[x]) bestS.push_back(x);} }
void dfs(int i){ if(i>h){eval();return;} dfs(i+1); if(okAdd(i)){inS[i]=inS[(n-i)%n]=1; dfs(i+1); inS[i]=inS[(n-i)%n]=0;} }
int main(int argc,char**argv){ int a=atoi(argv[1]),b=atoi(argv[2]);
 for(n=a;n<=b;n++){ h=n/2; inS.assign(n,0); best=-1; C.assign(n,vector<double>(n)); for(int j=0;j<n;j++)for(int x=0;x<n;x++)C[j][x]=cos(2*M_PI*j*x/(double)n);
  dfs(1); printf("n=%d best=%.6f (4/25=0.16) S=",n,best); for(int x:bestS)printf("%d,",x); printf("\n"); fflush(stdout);} }
