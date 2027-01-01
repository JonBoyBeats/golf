"""The field builder: simulated opponents for any salary-cap slate. Draw legal lineups, then weight them until every player's ownership, and how much salary people spend, both match; then sample."""
import numpy as np
def level(w,sal,k,total):                                  # tilt chances by salary so random lineups cost about the right amount
    z=(sal-sal.mean())/1000; lo,hi=-6.,6.
    for _ in range(25):
        m=(lo+hi)/2; v=w*np.exp(m*z); lo,hi=(lo,m) if (v*sal).sum()/v.sum()*k>total else (m,hi)
    return v
def draw(w,sal,k,M,rng,lo,hi=50000,legal=None,tries=60):
    out=[]; got=0; q=np.flatnonzero(w>np.sort(w)[-k-1]*1e-5); iw=(1/w[q]).astype(np.float32)
    for _ in range(tries):
        g=rng.standard_exponential((20000,len(q)),dtype=np.float32)*iw; l=q[np.argpartition(g,k,1)[:,:k]]; s=sal[l].sum(1); l=l[(s>=lo)&(s<=hi)]
        if legal is not None: l=l[legal(l)]
        out.append(l); got+=len(l)
        if got>=M: break
    return np.concatenate(out)[:M]
def build(own,sal,M,rng,lo=48000,spend=None,pool=30000,it=60,legal=None,total=49700,extra=None,skip_salary=False):
    """own sums to lineup size. spend = (edges, shares): how often lineups land in each salary band. extra = a fixed log weight per lineup (function of the lineups)."""
    k=int(round(own.sum())); w=np.clip(own,1e-4,.97); o=w/(1-w)
    j=int(np.argmax(own)); star=own[j]>.3 and not skip_salary; a=(0 if skip_salary else lo,10**6 if skip_salary else 50000,legal)
    if star:                                               # a huge favorite: draw lineups with him and without him separately, so there are plenty of both
        r=np.delete(np.arange(len(w)),j); lv=np.zeros(len(w)); lv[r]=level(o[r],sal[r],k-1,total-sal[j]); wi=lv.copy(); wi[j]=lv.sum()*1e6; wo=np.zeros(len(w)); wo[r]=level(o[r],sal[r],k,total)
        m=int(pool*min(own[j],.9)); l=np.concatenate([draw(wi,sal,k,m,rng,*a),draw(wo,sal,k,pool-m,rng,*a)]); assert len(l)>.9*pool
    else: l=draw(o if skip_salary else level(o,sal,k,total),sal,k,pool,rng,*a)
    n=len(w); g=np.zeros(n); h=extra(l) if extra else np.zeros(len(l))
    if spend: b=np.clip(np.searchsorted(spend[0],sal[l].sum(1),'right')-1,0,len(spend[1])-1); u=np.zeros(len(spend[1]))
    q=h; p=np.exp(q-q.max()); p/=p.sum()
    best=(9,p); step=.6
    for r in range(it):
        c=np.bincount(l.ravel(),np.repeat(p,k),n); miss=np.abs(c-own).max(); s=np.bincount(b,p,len(u)) if spend else 0
        if spend: miss+=.2*np.abs(s-spend[1]).max()
        if miss<best[0]: best=(miss,p)
        elif r>10: step=max(step*.9,.08)                   # overshooting: smaller steps
        g+=step*np.log((own+.0005)/(c+.0005)); q=h+g[l].sum(1)
        if spend: u+=step*np.log((spend[1]+1e-4)/(s+1e-4)); q=q+u[b]
        p=np.exp(q-q.max()); p/=p.sum()
    p=best[1]
    return l[rng.choice(len(l),M,p=p)],1/(p**2).sum()
def legal_cbb(pos):
    G=np.array(['G' in p for p in pos]); F=np.array(['F' in p or 'C' in p for p in pos]); return lambda l:(G[l].sum(1)>=3)&(F[l].sum(1)>=3)
def legal_nba(pos):
    P={x:np.array([x in p.split('/') for p in pos]) for x in('PG','SG','SF','PF','C')}; g=P['PG']|P['SG']; f=P['SF']|P['PF']
    return lambda l:np.all([v[l].sum(1)>=1 for v in P.values()],0)&(g[l].sum(1)>=3)&(f[l].sum(1)>=3)&((P['C']&~f)[l].sum(1)<=2)
def crowd(own,lam):                                        # some people play mostly popular golfers, some mostly unpopular: widen the spread of total ownership
    def h(l): t=own[l].sum(1); return lam*np.minimum(((t-t.mean())/t.std())**2,9)
    return h
