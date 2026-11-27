#include <bits/stdc++.h>
using namespace std;
// faster local search: make/break scores, focused random walk (WalkSAT-style) on cardinality constraints
int main(int argc,char**argv){
  const char* cf=argv[1]; int k=atoi(argv[2]); double secs=atof(argv[3]); unsigned seed=argc>4?atoi(argv[4]):1; double wp=argc>5?atof(argv[5]):0.3;
  vector<int> st,lits,R; ifstream in(cf); string line; int nv=0;
  while(getline(in,line)){ istringstream ss(line); int L; ss>>L; int r=(1<<(k-1))-2*L+1; vector<int> ls; int x; while(ss>>x){ls.push_back(x); nv=max(nv,x/3+1);} if(r<=0) continue; st.push_back(lits.size()); for(int l:ls) lits.push_back(l); R.push_back(r);} 
  int m=R.size(); st.push_back(lits.size()); fprintf(stderr,"vars %d cons %d\n",nv,m);
  vector<int> oc(nv*3+1,0); for(int l:lits) oc[l+1]++; for(int i=0;i<nv*3;i++) oc[i+1]+=oc[i];
  vector<int> occ(lits.size()); { vector<int> fill(oc.begin(),oc.end()-1); for(int c=0;c<m;c++) for(int t=st[c];t<st[c+1];t++) occ[fill[lits[t]]++]=c; }
  mt19937 rng(seed); vector<int> val(nv); for(auto&v:val) v=rng()%3;
  vector<int> off(m,0); for(int c=0;c<m;c++) for(int t=st[c];t<st[c+1];t++) if(val[lits[t]/3]==lits[t]%3) off[c]++;
  vector<int> unsat, pos(m,-1); long tot=0;
  for(int c=0;c<m;c++){ if(off[c]<R[c]){pos[c]=unsat.size(); unsat.push_back(c); tot+=R[c]-off[c];} }
  auto upd=[&](int c,int d){ int o=off[c]; bool was=o<R[c]; tot-=max(0,R[c]-o); off[c]+=d; tot+=max(0,R[c]-off[c]); bool now=off[c]<R[c]; if(was&&!now){int i=pos[c],last=unsat.back(); unsat[i]=last; pos[last]=i; unsat.pop_back(); pos[c]=-1;} else if(!was&&now){pos[c]=unsat.size(); unsat.push_back(c);} };
  auto score=[&](int v,int w){ // approx change in tot
    int ov=val[v]; long d=0; for(int t=oc[v*3+ov];t<oc[v*3+ov+1];t++){int c=occ[t]; if(off[c]<=R[c]) d++;} for(int t=oc[v*3+w];t<oc[v*3+w+1];t++){int c=occ[t]; if(off[c]<R[c]) d--;} return d; };
  auto t0=chrono::steady_clock::now(); long it=0,best=tot; vector<int> bestv=val; uniform_real_distribution<double> U(0,1);
  while(tot>0){
    if((it&1023)==0){ double el=chrono::duration<double>(chrono::steady_clock::now()-t0).count(); if(el>secs) break; if((it&((1<<17)-1))==0) fprintf(stderr,"it %ld tot %ld unsat %zu best %ld t %.0f\n",it,tot,unsat.size(),best,el);} 
    it++;
    int c=unsat[rng()%unsat.size()];
    int bv=-1,bw=-1; long bd=LLONG_MAX; int cnt=0;
    if(U(rng)<wp){ int t=st[c]+rng()%(st[c+1]-st[c]); bv=lits[t]/3; bw=lits[t]%3; if(val[bv]==bw) continue; }
    else for(int t=st[c];t<st[c+1];t++){ int v=lits[t]/3,w=lits[t]%3; if(val[v]==w) continue; long d=score(v,w); if(d<bd){bd=d;bv=v;bw=w;cnt=1;} else if(d==bd && rng()%(++cnt)==0){bv=v;bw=w;} }
    if(bv<0) continue;
    int ov=val[bv]; for(int t=oc[bv*3+ov];t<oc[bv*3+ov+1];t++) upd(occ[t],-1); for(int t=oc[bv*3+bw];t<oc[bv*3+bw+1];t++) upd(occ[t],+1); val[bv]=bw;
    if(tot<best){best=tot; bestv=val;}
  }
  fprintf(stderr,"final tot %ld best %ld it %ld\n",tot,best,it);
  if(best==0){ FILE*f=fopen((string(cf)+".lsol").c_str(),"w"); for(int v=0;v<nv;v++) fprintf(f,v?" %d":"%d",bestv[v]); fprintf(f,"\n"); fclose(f); printf("SOLVED\n"); } else printf("best deficit %ld\n",best);
}
