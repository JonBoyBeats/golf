"""A first golf simulation and field, tested on past DraftKings slates. Research only.
Golfer: each round = Data Golf strokes + luck (plus a small shared tee-time draw effect), cut after two rounds, finish points, scoring points.
Field: lineups drawn so that golfer ownership matches the real contest's. Projections here are only Data Golf's odds turned into average DK points (fit on other years)."""
import sys,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'score_v1')); import locked as L
K=L.H/'dk'; FP=[(1,30),(2,20),(3,18),(4,16),(5,14),(6,12),(7,10),(8,9),(9,8),(10,7),(15,6),(20,5),(25,4),(30,3),(40,2),(50,1)]
def finpts(r):                                            # finish position -> DraftKings finish points
    o=np.zeros(r.shape); p=0
    for c,v in FP: o[(r>p)&(r<=c)]=v; p=c
    return o
def load():
    f={}
    for q in sorted(K.glob('*.gz')): d=L.rd(q); f.setdefault(L.D(d['event_completed']),[]).append(d)
    O=[]; 
    for r in L.run([2020,2021,2022,2023,2024])+L.run([2025,2026]):
        ids=[int(g) for g in r['ids']]; b=max(f.get(r['end'],[]),key=lambda d:len(set(ids)&{p['dg_id'] for p in d['dfs_points']}),default=None)
        if b is None: continue
        D={p['dg_id']:p for p in b['dfs_points'] if p.get('salary') and p.get('ownership') is not None}; k=np.array([g in D for g in ids])
        if k.sum()<100 or not r['hascut']: continue
        g=lambda c:np.array([D[i][c] for i in np.array(ids)[k]],float); own=g('ownership'); pc=r['pc'][k]
        if own.sum()<4.5: continue
        fin=[str(D[i]['fin_text']).strip() for i in np.array(ids)[k]]
        O.append(dict(year=r['year'],event=r['event'],x=r['x'][k],pc=pc,p20=r['p20'][k],p10=r['p10'][k],sal=g('salary'),pts=g('total_pts'),own=own*6/own.sum(),finp=g('finish_pts'),hole=g('hole_score_pts')+g('streak_pts')+g('bogey_free_pts')+g('sub_70_pts')+g('hole_in_one_pts'),cut=np.array([t not in('CUT','WD','DQ','MDF') for t in fin]),raw=r['raw'][k]))
    return O
def proj(O):                                              # Data Golf's odds -> average DK points, weights from the other years
    F=lambda o:np.c_[np.ones(len(o['x'])),o['pc'],o['p20'],o['p10'],o['p10']**2]
    for y in {o['year'] for o in O}:
        T=[o for o in O if o['year']!=y]; b=np.linalg.lstsq(np.concatenate([F(o) for o in T]),np.concatenate([o['pts'] for o in T]),rcond=None)[0]
        for o in O:
            if o['year']==y: o['proj']=F(o)@b
def points(o,N,rng,sd=2.72,week=.55,wave=.18,slope=2.55,base=30.,noise=4.6):   # N simulated tournaments: golfers' DK points
    n=len(o['x']); w=rng.random((N,n))<.5; d=rng.normal(0,wave,(N,1)); sk=o['x']+rng.normal(0,week,(N,n)); a=sk*2+np.where(w,d,-d)*2+rng.normal(0,sd*2**.5,(N,n)); m=-np.partition(-a,70,1)[:,70:71]   # top 65 and ties is about 70 golfers
    mk=a>m
    b=a+sk*2+rng.normal(0,sd*2**.5,(N,n)); t=np.where(mk,b,-1e6+a); rk=np.empty((N,n)); np.put_along_axis(rk,np.argsort(-t,1),np.broadcast_to(np.arange(1,n+1.),(N,n)).copy(),1)
    hole=np.where(mk,2*base-.5+slope*b,base+3.3+slope*a)+rng.normal(0,noise,(N,n))*np.where(mk,2**.5,1); return hole+np.where(mk,finpts(rk),0),mk,rk
def draw(w,sal,M,rng,lo,hi=50000):                        # M random six-golfer lineups, chance by weight, inside a salary range
    out=[]; got=0; q=np.flatnonzero(w>w.sum()*1e-5); iw=(1/w[q]).astype(np.float32)
    for _ in range(40):
        g=rng.standard_exponential((min(20000,3*M),len(q)),dtype=np.float32)*iw; l=q[np.argpartition(g,6,1)[:,:6]]; s=sal[l].sum(1); l=l[(s>=lo)&(s<=hi)]; out.append(l); got+=len(l)
        if got>=M: break
    return np.concatenate(out)[:M]
def level(w,sal,total=49400.):                            # tilt chances by salary so random lineups cost about the right amount
    lo,hi=-4.,4.
    for _ in range(25):
        m=(lo+hi)/2; v=w*np.exp(m*(sal-8000)/1000)
        if (v*sal).sum()/v.sum()*6>total: hi=m
        else: lo=m
    return v
def field(own,sal,M,rng,lo=48800,it=40,pool=24000):       # draw legal lineups, then weight them until every golfer's ownership matches, then resample
    w=np.clip(own,1e-4,.97); l=draw(level(w/(1-w),sal),sal,pool,rng,lo); g=np.zeros(len(w)); p=np.ones(len(l))/len(l)
    for _ in range(it):
        c=np.bincount(l.ravel(),np.repeat(p,6),len(w)); g+=.7*np.log((own+.0005)/(c+.0005)); q=g[l].sum(1); p=np.exp(q-q.max()); p/=p.sum()
    return l[rng.choice(len(l),M,p=p)]
