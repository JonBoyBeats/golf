"""People with two or more entries in 2026 RickRunGood: how alike were they, and did spreading help?"""
from claims import *; from collections import defaultdict; from itertools import combinations
by=defaultdict(list); [by[e[0]].append(i) for i,e in enumerate(d['E'])]
rng=np.random.default_rng(0); same=lambda a,b,c=range(31):np.mean([P[a][j]==P[b][j] for j in c if P[a][j] and P[b][j]] or [np.nan])
r=rng.integers(0,n,(4000,2)); print('two random entries, same golfer same week:',f'{np.nanmean([same(a,b) for a,b in r if a!=b]):.1%}')
U=[v for v in by.values() if 2<=len(v)<=4 and made[v].mean()>.9]; o=np.array([np.mean([same(a,b) for a,b in combinations(v,2)]) for v in U]); ob=np.array([np.mean([same(a,b,BIG) for a,b in combinations(v,2)]) for v in U])
print(len(U),'people with 2-4 entries who kept picking; average overlap',f'{o.mean():.0%}, big events {ob.mean():.0%}; quarter lines {np.percentile(o,[25,50,75]).round(2)}')
q=np.array_split(np.argsort(o),4)
for k,i in enumerate(q):
    V=[U[x] for x in i]; f=[x for v in V for x in v]; print(f'  {"most spread,second,third,most alike".split(",")[k]:12} overlap {o[i].mean():.0%} | entries cashed {cash[f].mean():.1%} | at least one cashed {np.mean([cash[v].any() for v in V]):.1%} | two or more cashed {np.mean([cash[v].sum()>1 for v in V]):.1%} | best finish in top 1% {np.mean([top[v].any() for v in V]):.1%} | average money {T[f].mean()/1e6:.1f}M')
star=['Scottie Scheffler','Rory McIlroy']; 
for g in star:
    w=[[P[i].index(g) for i in v if g in P[i]] for v in U]; w=[x for x in w if len(x)>1]; print(g,'used on two or more entries by',len(w),'| same event every time',f'{np.mean([len(set(x))==1 for x in w]):.0%}')
