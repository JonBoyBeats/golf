"""Do One and Done players over-pick good course history? 2026 RickRunGood picks against Data Golf odds and our course-history number."""
import sys,gzip,json,re,unicodedata,numpy as np; from pathlib import Path; from collections import Counter
R0=Path(__file__).resolve().parents[3]; sys.path.insert(0,str(R0/'data/research/score_v1')); import locked as L
nm=lambda s:re.sub('[^a-z]','',re.sub(r'\b(jr|sr|ii|iii|iv)\b','',unicodedata.normalize('NFKD',s.replace('ø','o').lower()).encode('ascii','ignore').decode()))
fl=lambda s:nm(' '.join(reversed(s.split(', ')))) if ', ' in s else nm(s)
d=json.load(gzip.open(R0/'oad/history/rickrungood_2026.json.gz','rt')); P=d['P']; EV=d['ev']
R=L.run([2026]); print(len(R),'2026 events available; keys',list(R[0])[:30]); ev=lambda s:set(re.findall('[a-z]+',s.lower()))-{'the','championship','tournament','open','in','of','by','presented','invitational','classic'}
names={s['dg_id']:fl(s['player_name']) for e in L.rd(L.H/'rounds/pga_2026.json.gz').values() for s in e.get('scores',[])}
pre=L.rd(L.H/'rounds/pga_2026.json.gz')
from datetime import date
G=sorted({nm(q) for p in P for q in p if q}); gi={g:i for i,g in enumerate(G)}; U=np.full((len(P),len(G)),99)   # event index at which each entry used each golfer
for a,p in enumerate(P):
    for j,q in enumerate(p):
        if q: U[a,gi[nm(q)]]=j
Q=[]
for j,(dt,name,mo,pos) in enumerate(EV):
    t=date.fromisoformat(dt).toordinal(); played={nm(k) for k in mo}; best=[(len(played&{names.get(int(i)) for i in r['ids']}),n) for n,r in enumerate(R) if 0<=r['end']-t<=6]
    c=[R[n] for k,n in sorted(best,reverse=True)[:1] if k>.6*len(played)]
    if not c: print('  not available:',name); continue
    r=c[0]; cnt=Counter(nm(p[j]) for p in P if p[j]); N=sum(cnt.values()); I=r['ids']; h=r['Z'][:,6]; x=r['x']
    y=np.array([cnt.get(names.get(int(i),''),0)/N for i in I]); cov=y.sum()
    left=np.array([1-(U[:,gi[names[int(i)]]]<j).mean() if names.get(int(i)) in gi else 1. for i in I])
    top=np.argsort(-x)[:60]; g=top[~np.isnan(h[top])]
    if len(g)<20: continue
    z=lambda v:(v-v.mean())/v.std(); A=np.c_[np.ones(len(g)),z(x[g]),z(x[g])**2,left[g],z(h[g])]; b=np.linalg.lstsq(A,np.log(y[g]+.002),rcond=None)[0]; d2=(r['sg']-x)[g]; Q.append((b[4],cov,np.corrcoef(h[g],np.nan_to_num(d2-np.nanmean(d2)))[0,1]))
Q=np.array(Q); rng=np.random.default_rng(0); B=Q[rng.integers(0,len(Q),(4000,len(Q))),0].mean(1); print(len(Q),'events, picks matched',f'{Q[:,1].mean():.0%}'); print('popularity change for one step better history, same Data Golf number: x%.2f [%.2f, %.2f]; positive in %d of %d'%(np.exp(Q[:,0].mean()),*np.exp(np.percentile(B,[5,95])),(Q[:,0]>0).sum(),len(Q))); print('history against how they then played: correlation %.3f'%Q[:,2].mean())
