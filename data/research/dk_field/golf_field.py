"""Golf opponents for every slate. 2025-26: builder health only, no results opened."""
import sys,numpy as np
from pathlib import Path
from multiprocessing import Pool
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'dk_sim')); import sim as S; import field as F
E=np.array([0,49000,49300,49500,49600,49700,49800,49900,50000]); TIGHT=np.array([.013,.015,.026,.026,.044,.072,.125,.231,.448]); LOOSE=np.array([.10,.09,.10,.07,.08,.10,.13,.15,.18])   # TIGHT = college and NBA average; LOOSE = a guess at golfers leaving more unspent
MID=np.array([48300,49150,49400,49550,49650,49750,49850,49950,50000.])
def spend_for(mean,base=TIGHT):                            # real average spend = ownership x salary, known each week; tilt the college/NBA pattern until its average agrees
    lo,hi=-30.,30.; z=(MID-49800)/1000; base=base/base.sum()
    for _ in range(50):
        m=(lo+hi)/2; s=base*np.exp(m*z-np.max(m*z)); s/=s.sum(); lo,hi=(lo,m) if (s*MID).sum()>mean else (m,hi)
    return s
def golf(own,sal,M,rng,spend=None,lam=.25):
    own=own*6/own.sum(); return F.build(own,sal,M,rng,lo=46500,spend=(E,spend_for((own*sal).sum()) if spend is None else spend/spend.sum()),total=min(49850,(own*sal).sum()),extra=F.crowd(own,lam),it=80,pool=30000)
def one(a):
    o,s=a; rng=np.random.default_rng(s); L,e=golf(o['own'],o['sal'],10000,rng); n=len(o['sal']); c=np.bincount(L.ravel(),minlength=n)/len(L); u,k=np.unique(np.sort(L,1),axis=0,return_counts=True); r=[len(L),np.abs(c-o['own']).max(),e,k[k>1].sum()/len(L),o['own'][L].sum(1).mean(),np.median(o['own'][L].sum(1)),o['sal'][L].sum(1).mean(),o['sal'].max()]
    return r+([(o['cut'][L].sum(1)==j).mean() for j in (6,5)] if o['year']<2025 else [np.nan]*2)
if __name__=='__main__':
    O=S.load()
    with Pool(4) as q: X=np.array(q.map(one,[(o,i) for i,o in enumerate(O)],chunksize=4))
    y=np.array([o['year'] for o in O]); print(len(O),'slates, smallest field',X[:,0].min(),'| worst golfer miss: average %.1f points, worst slate %.1f'%(100*X[:,1].mean(),100*X[:,1].max()),'| slates over 3 points:',[(o['event'],o['year'],round(100*x[1],1),int(x[7])) for o,x in zip(O,X) if x[1]>.03])
    print('usable lineups in the draw, lowest/10th pct/median',np.percentile(X[:,2],[0,10,50]).round(),'| entries sharing a lineup',X[:,3].mean().round(3)); print('total ownership per lineup: average %.0f%%, median %.0f%%; salary %.0f'%(100*X[:,4].mean(),100*X[:,5].mean(),X[:,6].mean()))
    g=y<2025; print('2020-24: 6/6 %.1f%% (middle 80%% of weeks %.1f to %.1f), 5/6 %.1f%%'%(100*X[g,8].mean(),*np.percentile(100*X[g,8],[10,90]),100*X[g,9].mean()))
    for o,x in zip(O,X):
        if o['year']==2020 and ('emorial' in o['event'] or 'orkday' in o['event'] or 'Rocket' in o['event']): print('  ',o['event'],o['year'],'6/6 %.1f%%, 5/6 %.1f%%'%(100*x[8],100*x[9]))
