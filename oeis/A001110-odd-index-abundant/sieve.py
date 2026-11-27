import pickle, math, numpy as np
r = pickle.load(open('rank.pkl', 'rb'))
el = {p: (r[p] if r[p] % 2 else r[p] // 2) for p in r if r[p] % 4 != 0}
M = 10**6
L = np.zeros(M + 1)
for p, e in el.items():
    L[e::e] += math.log(1 + 1/p + 1/p**2)
odd = np.arange(M + 1) % 2 == 1
idx = np.where(odd & (L > math.log(2)))[0]
print('odd n <= 1e6 with lower bound > 2:', len(idx), 'smallest', idx[:15].tolist())
for n in idx[:5]: print(n, round(math.exp(L[n]), 5))
# best bound among odd n <= 1e6
j = np.argmax(np.where(odd, L, 0)); print('max bound', j, math.exp(L[j]))
