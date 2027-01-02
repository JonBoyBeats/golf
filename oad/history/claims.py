"""Do PoolGenius's claims hold in the full 2026 RickRunGood picks? 5,556 entries, 31 events."""
import gzip,json,numpy as np
from pathlib import Path
from collections import Counter
d=json.load(gzip.open(Path(__file__).parent/'rickrungood_2026.json.gz','rt')); P=d['P']; S=np.array(d['S'],float); EV=d['ev']; n=len(P)
T=S.sum(1); rank=np.empty(n,int); rank[np.argsort(-T,kind='stable')]=np.arange(1,n+1)
POP=[Counter(r[j] for r in P) for j in range(31)]; made=np.array([[p is not None for p in r] for r in P]); live=made.sum(0)
pop=np.array([[POP[j][r[j]]/live[j] if r[j] else np.nan for j in range(31)] for r in P]); first=np.array([max(EV[j][2].values()) for j in range(31)])
win=np.array([[bool(r[j]) and EV[j][3][r[j]]==1 for j in range(31)] for r in P]); BIG=[j for j,e in enumerate(EV) if any(k in e[1] for k in('Pebble','Genesis Inv','Arnold','Players','Masters','Heritage','Miami','Truist','PGA Champ','Memorial','U.S. Open','Travelers','The Open','St. Jude','BMW'))]
top=rank<=55; mid=(rank>n*.4)&(rank<=n*.6); cash=rank<=531
if __name__=='__main__':
    for nm,m in(('top 1%',top),('cashed, not top 1%',cash&~top),('middle fifth',mid)): print(f'{nm:20} winners {win[m].sum(1).mean():.1f} | $1M+ weeks {(S[m]>=1e6).sum(1).mean():.1f} | zero weeks {(S[m]==0).sum(1).mean():.1f} | share from best five {np.mean(np.sort(S[m],1)[:,-5:].sum(1)/T[m]):.0%} | share from the {len(BIG)} big events {np.mean(S[m][:,BIG].sum(1)/T[m]):.0%} | missed picks {(~made[m]).sum(1).mean():.1f}')
    print('missed picks: made all',(made.all(1)).sum(),'| missed 1-3',((~made).sum(1)).clip(0,4).tolist().count(1)+((~made).sum(1)).clip(0,4).tolist().count(2)+((~made).sum(1)).clip(0,4).tolist().count(3),'| 4+',((~made).sum(1)>3).sum(),'| no pick by event',[int(n-x) for x in live])
    H=slice(0,15)
    for nm,m in(('everyone',np.ones(n,bool)),('made every first-half pick',made[:,H].all(1))):
        v=np.nanmean(np.where(made[:,H],pop[:,H],np.nan),1); I=np.where(m)[0]; q=np.array_split(I[np.argsort(v[I])],5); print(nm,len(I)); [print(f'   fifth {k+1}: average popularity {v[i].mean():.1%} | top 1% {top[i].mean():.1%} | cashed {cash[i].mean():.1%} | first-half money {S[i][:,H].sum(1).mean()/1e6:.1f}M | second-half {S[i][:,15:].sum(1).mean()/1e6:.1f}M') for k,i in enumerate(q)]
    print('event | winner, his popularity | most popular, what he made | average per pick: top pick, others outside top 10')
    a=b=0
    for j,(dt,nmv,mo,pos) in enumerate(EV):
        c=[(g,k) for g,k in POP[j].most_common() if g]; w=[g for g in pos if pos[g]==1]; t=c[0]; rest=c[10:]; r=sum(mo[g]*k for g,k in rest)/max(1,sum(k for _,k in rest)); a+=mo[t[0]]; b+=r
        print(f'{"*" if j in BIG else " "} {dt} {nmv[:24]:24} | {(w[0] if w else "nobody had him"):20} {POP[j][w[0]]/live[j] if w else 0:5.1%} | {t[0]:20} {t[1]/live[j]:5.1%} ${mo[t[0]]/1e3:,.0f}K | {r/1e3:,.0f}K | field average {S[made[:,j],j].mean()/1e3:,.0f}K')
    print(f'per event: most popular ${a/31/1e3:,.0f}K, outside top 10 ${b/31/1e3:,.0f}K')
