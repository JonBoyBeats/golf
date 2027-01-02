"""Is 'popular picks do better' real, or a few lucky popular winners? Ranges are 90%, resampling events."""
import numpy as np; from claims import *
rng=np.random.default_rng(0); B=rng.integers(0,31,(4000,31)); ci=lambda v:(lambda b:f'{np.mean(v):+.0f} [{np.percentile(b,5):+.0f}, {np.percentile(b,95):+.0f}]')(np.asarray(v)[B].mean(1))
F=np.array([S[made[:,j],j].mean() for j in range(31)])/1e3
print('money per pick against that week\'s average pick, $K')
for nm,lo,hi in (('under 1%',0,.01),('1-3%',.01,.03),('3-6%',.03,.06),('6-10%',.06,.10),('10-15%',.10,.15),('over 15%',.15,1)):
    v=[];c=0
    for j in range(31):
        m=(pop[:,j]>=lo)&(pop[:,j]<hi); c+=m.sum(); v.append(S[m,j].mean()/1e3-F[j] if m.any() else 0)
    print(f'  {nm:9} {c:6} picks {ci(v)}')
t=[POP[j].most_common(2)[0][0] or POP[j].most_common(2)[1][0] for j in range(31)]; m1=np.array([[r[j]==t[j] for j in range(31)] for r in P]); rk=[{g:i for i,(g,_) in enumerate([x for x in POP[j].most_common() if x[0]])} for j in range(31)]; out=np.array([[r[j] is not None and rk[j][r[j]]>=10 for j in range(31)] for r in P])
print(f'pooled per pick: most popular ${S[m1].mean()/1e3:,.0f}K, outside top 10 ${S[out].mean()/1e3:,.0f}K, all picks ${S[made].mean()/1e3:,.0f}K'); mi=np.arange(31)!=14; print(f'  without Miami: ${S[:,mi][m1[:,mi]].mean()/1e3:,.0f}K, ${S[:,mi][out[:,mi]].mean()/1e3:,.0f}K, all ${S[:,mi][made[:,mi]].mean()/1e3:,.0f}K')
def fifths(drop,label):
    k=[j for j in range(15) if j not in drop]; a=[j for j in range(31) if j not in drop]; ok=np.where(made[:,:15].all(1))[0]; TT=S[:,a].sum(1); rr=np.empty(n); rr[np.argsort(-TT,kind='stable')]=np.arange(1,n+1); v=pop[ok][:,k].mean(1); q=np.array_split(ok[np.argsort(v)],5); print(label); print('   top 1%: ',' '.join(f'{(rr[i]<=55).mean():.1%}' for i in q),'| cashed:',' '.join(f'{(rr[i]<=531).mean():.1%}' for i in q))
fifths([],'unpopular to popular, all events'); fifths([14],'without Miami (Young)'); fifths([13,14],'without Miami and RBC Heritage (Young, Fitzpatrick)'); fifths([3,9,13,14],'also without Gotterup at Phoenix and Fitzpatrick at Valspar')
u=(pop[:,:15]<.02); k=u.sum(1); ok=made[:,:15].all(1); print('first-half picks under 2%:'); [print(f'   {a}-{b}: {((k>=a)&(k<=b)&ok).sum()} entries, top 1% {top[(k>=a)&(k<=b)&ok].mean():.1%}, cashed {cash[(k>=a)&(k<=b)&ok].mean():.1%}') for a,b in((0,0),(1,2),(3,4),(5,15))]
print('average of the week\'s most popular share',f'{np.mean([POP[j][t[j]]/live[j] for j in range(31)]):.1%}','| picks under 2% by top 1%:',f'{(pop[top]<.02).sum(1).mean():.1f}','middle:',f'{(pop[mid]<.02).sum(1).mean():.1f}')
w=win&(pop<.03); bigw=w[:,BIG]; x=bigw.any(1); print('hit a big event winner under 3%:',x.sum(),f'top 1% {top[x].mean():.1%}, cashed {cash[x].mean():.1%}'); y=(win&(pop>=.03))[:,BIG].any(1); print('hit a big event winner at 3% or more:',y.sum(),f'top 1% {top[y].mean():.1%}, cashed {cash[y].mean():.1%}')
nw=win[:,BIG].sum(1); [print(f'   big winners {k}: {(nw==k).sum()} entries, cashed {cash[nw==k].mean():.0%}, top 1% {top[nw==k].mean():.1%}') for k in range(5) if (nw==k).any()]
