# Independent check: reads code words (strings over 0,1,2), one per line,
# checks they are distinct, of equal length, and every 3 distinct words
# have a coordinate where all three symbols differ.
import sys, itertools
def check(words):
    n=len(words[0]); assert all(len(w)==n and set(w)<= set('012') for w in words)
    assert len(set(words))==len(words), "duplicates"
    cols=list(zip(*words))
    for a,b,c in itertools.combinations(range(len(words)),3):
        ok=False
        for col in cols:
            if len({col[a],col[b],col[c]})==3: ok=True; break
        if not ok: return False,(words[a],words[b],words[c])
    return True,None
if __name__=="__main__":
    words=[l.strip() for l in open(sys.argv[1]) if l.strip()]
    ok,bad=check(words); print(len(words), len(words[0]), "TRIFFERENT" if ok else "NOT trifferent", bad or "")
