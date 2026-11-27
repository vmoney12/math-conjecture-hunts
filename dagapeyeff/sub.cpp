// Homophonic/mono substitution solver by simulated annealing on quadgram log-probs.
// stdin: lines, each a space-separated sequence of symbol ids (0..S-1). One solve per line.
// argv: quadgram file, restarts, iters, mode(0=homophonic many-to-one,1=one-to-one)
#include <bits/stdc++.h>
using namespace std;
static float Q[26*26*26*26];
mt19937_64 rng(12345);
double score(const vector<int>& p){ double s=0; for(size_t i=0;i+3<p.size();i++) s+=Q[((p[i]*26+p[i+1])*26+p[i+2])*26+p[i+3]]; return s; }
int main(int argc,char**argv){
  {FILE*f=fopen(argv[1],"rb"); fread(Q,sizeof(float),26*26*26*26,f); fclose(f);}
  int R=atoi(argv[2]); long IT=atol(argv[3]); int mode=atoi(argv[4]);
  string line; int ln=0;
  while(getline(cin,line)){
    stringstream ss(line); vector<int> c; int x; while(ss>>x) c.push_back(x);
    if(c.empty()) continue; int S=*max_element(c.begin(),c.end())+1;
    vector<vector<int>> pos(S); for(size_t i=0;i<c.size();i++) pos[c[i]].push_back(i);
    double gbest=-1e18; vector<int> gkey;
    for(int r=0;r<R;r++){
      vector<int> key(S); 
      if(mode==1){ vector<int> L; for(int i=0;i<26;i++) if(i!=9) L.push_back(i); shuffle(L.begin(),L.end(),rng); for(int i=0;i<S;i++) key[i]=L[i%25]; }
      else for(int i=0;i<S;i++){ int v; do v=rng()%26; while(v==9); key[i]=v; }
      vector<int> p(c.size()); for(size_t i=0;i<c.size();i++) p[i]=key[c[i]];
      double cur=score(p), best=cur; vector<int> bkey=key;
      double T0=atof(getenv("T0")?getenv("T0"):"3"); double T=T0;
      for(long it=0;it<IT;it++){
        T=T0*(1.0-(double)it/IT)+0.01;
        if(mode==0){
          int s=rng()%S; int old=key[s]; int v; do v=rng()%26; while(v==9||v==old);
          key[s]=v; for(int q:pos[s]) p[q]=v;
          double ns=score(p);
          if(ns>=cur || exp((ns-cur)/T)*1e6>(rng()%1000000)){cur=ns;} else {key[s]=old; for(int q:pos[s]) p[q]=old;}
        } else {
          int a=rng()%S, b; // swap with another symbol or an unused letter
          b=rng()%(S+8);
          if(b<S){ if(a==b) continue; swap(key[a],key[b]); for(int q:pos[a]) p[q]=key[a]; for(int q:pos[b]) p[q]=key[b];
            double ns=score(p); if(ns>=cur || exp((ns-cur)/T)*1e6>(rng()%1000000)) cur=ns; else { swap(key[a],key[b]); for(int q:pos[a]) p[q]=key[a]; for(int q:pos[b]) p[q]=key[b]; }
          } else { // replace with an unused letter
            vector<int> used(26,0); for(int k:key) used[k]=1; vector<int> un; for(int i=0;i<26;i++) if(!used[i]&&i!=9) un.push_back(i); if(un.empty()) continue;
            int old=key[a]; int v=un[rng()%un.size()]; key[a]=v; for(int q:pos[a]) p[q]=v; double ns=score(p);
            if(ns>=cur || exp((ns-cur)/T)*1e6>(rng()%1000000)) cur=ns; else {key[a]=old; for(int q:pos[a]) p[q]=old;}
          }
        }
        if(cur>best){best=cur;bkey=key;}
      }
      if(best>gbest){gbest=best;gkey=bkey;}
    }
    string pt; for(int s:c) pt+=char('A'+gkey[s]);
    printf("%d %.2f %.4f %s\n", ln++, gbest, gbest/(c.size()-3), pt.c_str()); fflush(stdout);
  }
}
