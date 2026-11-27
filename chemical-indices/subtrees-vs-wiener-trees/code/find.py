import sys, collections
# reads "key W N" lines; reports degree classes with W(T)<W(T') and N(T)<N(T')
cls=collections.defaultdict(list)
for line in sys.stdin:
    k,w,nn=line.split(); cls[k].append((int(w),int(nn)))
found=0
for k,L in cls.items():
    L.sort()
    best=None  # min N among trees with strictly smaller W
    i=0
    while i<len(L):
        j=i
        while j<len(L) and L[j][0]==L[i][0]: j+=1
        if best is not None:
            for w,nn in L[i:j]:
                if nn>best[1]:
                    found+=1
                    if found<=5: print("class",k,"T: W=%d N=%d   T': W=%d N=%d"%(best[0],best[1],w,nn))
        for w,nn in L[i:j]:
            if best is None or nn<best[1]: best=(w,nn)
        i=j
print("classes",len(cls),"concordant pairs found (count of T' witnesses)",found)
