"""Before the bank step: what shape are the lineups that finish top 10, and how close does a plain bank come to them? Every second 2020 to 2024 slate. Top 10 = best ten different lineups in a simulated 10,000-entry field on real points."""
import sys; sys.path.insert(0,'/home/user/golf/data/research/dk_field')
import odds as Q,numpy as np
from multiprocessing import Pool
G=Q.G; S=Q.S; F=G.F
def shape(L,sal): s=sal[L]; hi=(s>=10000).sum(1); lo=(s<7000).sum(1); return np.array([((hi>=2)&(lo>=1)).mean(),((hi==0)&(lo==0)).mean(),hi.mean(),lo.mean(),(s.max(1)-s.min(1)).mean(),s.sum(1).mean()])
def one(a):
    o,s=a; rng=np.random.default_rng(s); n=len(o['sal']); L=G.golf(o['own'],o['sal'],10000,rng)[0]; U=np.unique(np.sort(L,1),axis=0); T=U[np.argsort(-o['pts'][U].sum(1))[:10]]; Tm=np.zeros((10,n),np.float32); Tm[np.arange(10)[:,None],T]=1
    out=[shape(L,o['sal']),shape(T,o['sal'])]; cov=[]
    for d in (5.,12.,None):                                # tight to Data Golf (toned down), loose, or no opinion at all
        w=np.exp((o['proj']-o['proj'].max())/d) if d else np.ones(n); b=F.draw(F.level(w,o['sal'],6,49600),o['sal'],6,50000,rng,48500); out.append(shape(b,o['sal'])); m=Tm@np.eye(n,dtype=np.float32)[b].sum(1).T
        for N in (10000,50000): h=m[:,:N].max(1); cov.append([(h>=6).mean(),(h>=5).mean(),(h>=4).mean(),len(np.unique(np.sort(b[:N],1),axis=0))])
    return out,cov
if __name__=='__main__':
    O=S.load(); S.proj(O); O=[o for o in O if o['year']<2025]
    with Pool(4) as q: Q.soften(O,q.map(Q.prep,[(o,i) for i,o in enumerate(O)],chunksize=3)); X=q.map(one,[(o,i) for i,o in enumerate(O)][::2],chunksize=2)
    A=np.array([x[0] for x in X]); m=A.mean(0); print(len(X),'slates\n'+f'{"":24}stars+scrubs  balanced  $10k+ golfers  under $7k  high-low gap  salary'); rng=np.random.default_rng(0)
    for k,r in zip(('field','real top 10 lineups','bank: tight','bank: loose','bank: no opinion'),m): print(f'{k:24}{r[0]:11.0%}{r[1]:10.0%}{r[2]:13.2f}{r[3]:13.2f}{r[4]:13.0f}{r[5]:10.0f}')
    D=A[:,1]-A[:,0]; I=rng.integers(0,len(D),(2000,len(D))); print('top 10 minus field (90 pct range): stars+scrubs [%.0f%%, %.0f%%], balanced [%.0f%%, %.0f%%]'%tuple(100*np.percentile(D[I,j].mean(1),p) for j in (0,1) for p in (5,95)))
    C=np.array([x[1] for x in X]).mean(0); print('\nshare of real top 10 lineups the bank holds: exactly | 5+ of 6 | 4+ of 6 | different lineups')
    for k,r in zip([f'{b}, {n}' for b in ('tight','loose','no opinion') for n in ('10,000','50,000')],C): print(f'{k:24}{r[0]:8.1%}{r[1]:9.0%}{r[2]:9.0%}{r[3]:10.0f}')
