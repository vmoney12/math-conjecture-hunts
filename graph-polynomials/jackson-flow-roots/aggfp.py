import sys,glob,re
files=sorted(glob.glob(sys.argv[1]+'/*.out'))
S=dict(count=0,V1=0,V2=0,br=0,c4=0,c4V1=0,c4V2=0); c4min=(9,''); hist=[0]*8; cand=[]
for f in files:
    for l in open(f):
        if l.startswith('SUMMARY_C4EC'):
            t=l.split(); S['c4']+=int(t[2]); S['c4V1']+=int(t[4]); S['c4V2']+=int(t[6]); m=float(t[8])
            if m<c4min[0]: c4min=(m,t[9] if len(t)>9 and t[9]!='hist' else '')
            hs=t[t.index('hist')+1:]; hist=[a+int(b) for a,b in zip(hist,hs)]
        elif l.startswith('SUMMARY'):
            t=l.split(); S['V1']+=int(t[2]); S['V2']+=int(t[4]); S['count']+=int(t[6]); S['br']+=int(t[t.index('bridge(F=0)')+1])
        elif ' V=' in l and not l.startswith('BAD'):
            cand.append(l)
print(len(files),'files',S,'c4ec_minroot',c4min,'c4ec_hist(<2.1..2.6,tau2)',hist)
open(sys.argv[1]+'_cand.txt','w').writelines(cand)
print('candidates',len(cand),'by ce:',{c:sum(1 for x in cand if x.split()[1]==c) for c in set(x.split()[1] for x in cand)})
