"""Jon's ladder: does a stat beat Data Golf at every level (made cut, top 30, 20, 10, 5)? 2020-2024 only. Effects are % change against Data Golf's average chance, per step."""
from common import *
ok=[d['hascut']==1]+[np.ones(n,bool)]*4; Rz=[top[:,k]-prob[:,k] for k in range(5)]; rng=np.random.default_rng(6)
print('average chance:',{LV[k]:f'{100*prob[ok[k],k].mean():.1f}%' for k in range(5)}); print('\n% better than Data Golf per step (+/- 90% range); * = range clears zero; last: years positive at each level')
def row(z):
    o=[slope(Rz[k],prob[:,k],z,ok[k]) for k in range(5)]; yrs=[sum(slope(Rz[k],prob[:,k],z,ok[k]&(yr==q))[0]>0 for q in range(2020,2025)) for k in range(5)]; return o,yrs
for s,z in ST.items():
    o,ys=row(z); print(f'{s:28}'+' '.join(f'{100*b/prob[ok[k],k].mean():+5.1f} +/-{164.5*se/prob[ok[k],k].mean():3.1f}{"*" if abs(b)>1.645*se else " "}' for k,(b,se) in enumerate(o))+f'  {ys}  '+('SAME WAY AT ALL FIVE' if len({b>0 for b,_ in o})==1 else ''))
c=np.zeros(3); N=300                                       # what pure luck gives: shuffle a real stat inside each event
zs=[ST['Tee to green form'],ST['Short putting'],ST['More double bogeys']]
for t in range(N):
    z=zs[t%3].copy()
    for i in R.idx: k=i[~np.isnan(z[i])]; z[k]=z[rng.permutation(k)]
    o=[slope(Rz[k],prob[:,k],z,ok[k]) for k in range(5)]; T=np.array([b/se for b,se in o]); same=len(set(T>0))==1; cl=(abs(T)>1.645).sum(); c+=[same,same and cl>=2,same and cl>=3]
print(f'\nLUCK CHECK, meaningless shuffled stats: same way at all five levels {100*c[0]/N:.0f}%; and clear at 2+ levels {100*c[1]/N:.0f}%; and clear at 3+ {100*c[2]/N:.0f}%')
