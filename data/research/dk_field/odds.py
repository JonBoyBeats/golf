"""Are the sim's odds honest? 2020 to 2024 golf only. 1,500 varied lineups a slate (half like the public's, half leaning to Data Golf's best): sim's chance of top 10% and top 1% against what happened."""
import golf_field as G,numpy as np,sys
from multiprocessing import Pool
S=G.S
def prep(a):                                              # each golfer's simulated average, and what the market (salary, projected ownership) says
    o,i=a; m=S.points(o,1500,np.random.default_rng(9000+i))[0].mean(0); own=o['own']; w=np.sqrt(np.clip(own,.0005,None)); w/=w.sum(); lo=np.log(np.clip(own,.0005,None)*np.exp(np.random.default_rng(i).normal(0,.3,len(own)))); c=lambda v:v-(v*w).sum(); return m,np.c_[c(m),c(o['sal']/1000),c(lo)],c(o['pts']),w
def soften(O,T):                                          # blend Data Golf toward the market, weights fitted on the other years
    for y in {o['year'] for o in O}:
        K=[k for o,k in zip(O,T) if o['year']!=y and o['year']<2025]; X=np.concatenate([k[1] for k in K]); Y=np.concatenate([k[2] for k in K]); w=np.concatenate([k[3] for k in K]); u=np.concatenate([o['own'] for o in O if o['year']!=y and o['year']<2025])>.005; X,Y,w=X[u],Y[u],w[u]; b=np.linalg.solve((X*w[:,None]).T@X,(X*w[:,None]).T@Y)
        for o,k in zip(O,T):
            if o['year']!=y: continue
            sl=np.polyfit(o['x'],k[0],1)[0]; o['x0']=o['x']; o['x']=o['x']+(k[1]@b-k[1][:,0])/sl; o['proj']=k[0].mean()+k[1]@b
def one(a):
    o,s,kw=a; rng=np.random.default_rng(s); n=len(o['sal']); L,_=G.golf(o['own'],o['sal'],8000,rng); own2=np.clip(o['own']*np.exp((o['proj']-np.average(o['proj'],weights=o['own']))/9),1e-4,.6); own2*=6/own2.sum()
    w=own2/(1-own2); C=np.r_[L[rng.choice(8000,750,replace=False)],G.F.draw(G.F.level(w,o['sal'],6,49750),o['sal'],6,750,rng,49000)]; H=np.zeros((len(C),n),np.float32); H[np.arange(len(C))[:,None],C]=1; B=np.zeros((8000,n),np.float32); B[np.arange(8000)[:,None],L]=1
    P=S.points(o,1000,rng,**kw)[0].astype(np.float32); f=P@B.T; l=np.quantile(f,[.9,.99],axis=1); c=P@H.T; pr=np.array([(c>v[:,None]).mean(0) for v in l]); a=o['pts'][C].sum(1); r=np.quantile(o['pts'][L].sum(1),[.9,.99]); return pr,np.array([a>v for v in r]),r,l.mean(1),np.median(o['pts'][L].sum(1)),np.median(f)
def report(X,tag):
    rng=np.random.default_rng(0); I=rng.integers(0,len(X),(1000,len(X))); print(tag)
    for k,nm,cut in ((0,'top 10%',[0,.04,.07,.10,.13,.17,1]),(1,'top 1%',[0,.003,.006,.01,.015,.022,1])):
        print(f'  {nm}: sim said -> happened [90% range], share of lineups')
        for a,b in zip(cut,cut[1:]):
            m=[(x[0][k]>=a)&(x[0][k]<b) for x in X]; N=np.array([g.sum() for g in m]); h=np.array([x[1][k][g].sum() for x,g in zip(X,m)]); e=np.array([x[0][k][g].sum() for x,g in zip(X,m)])
            if N.sum()<2000: continue
            q=h[I].sum(1)/np.maximum(N[I].sum(1),1); print(f'    {e.sum()/N.sum():6.2%} -> {h.sum()/N.sum():6.2%} [{np.percentile(q,5):.2%}, {np.percentile(q,95):.2%}]  {N.sum()/sum(len(x[0][k]) for x in X):.0%}')
    print('  field line, sim vs real: top ten %.0f vs %.0f, top one %.0f vs %.0f, middle %.0f vs %.0f'%tuple(v for z in ([np.mean([x[3][0] for x in X]),np.mean([x[2][0] for x in X])],[np.mean([x[3][1] for x in X]),np.mean([x[2][1] for x in X])],[np.mean([x[5] for x in X]),np.mean([x[4] for x in X])]) for v in z))
if __name__=='__main__':
    O=S.load(); S.proj(O); O=[o for o in O if o['year']<2025]; print(len(O),'slates')
    with Pool(4) as q:
        X=q.map(one,[(o,i,{}) for i,o in enumerate(O)],chunksize=3) if 'before' in sys.argv else None
        if X: report(X,'sim as it was')
        else: soften(O,q.map(prep,[(o,i) for i,o in enumerate(O)],chunksize=3)); report(q.map(one,[(o,i,{}) for i,o in enumerate(O)],chunksize=3),'after pulling golfers toward the market')
