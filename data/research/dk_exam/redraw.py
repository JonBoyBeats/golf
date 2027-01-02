"""After the exam: the same locked process with fresh bank draws. Not tuning; it shows how much one draw can move the numbers. usage: redraw.py exam|rehearsal [draws]"""
import sys; sys.path[:0]=['/home/user/golf/data/research/dk_cut','/home/user/golf/data/research/dk_fill']
import cut as C,fill as W,numpy as np
from multiprocessing import Pool
Q=C.B.Q; S=C.S
def one(a):
    i,o,D=a; out=[]; R=C.G.golf(o['own'],o['sal'],10000,np.random.default_rng((i,1)))[0]; n=len(o['sal']); g=o['own']*np.exp(np.random.default_rng((i,2)).normal(0,.3,n)); g*=6/g.sum(); r=np.sort(o['pts'][R].sum(1)); c6=np.log(np.clip(o['pc'],.02,1))
    for sd in range(1,D+1):
        L,t=C.layered(o,g,i+1000*sd,30000); f=1-np.searchsorted(r,o['pts'][L].sum(1),'left')/len(r); od=np.argsort(-(W.rk(o['proj'][L].sum(1))+W.rk(c6[L].sum(1))))[:5000]; k=f[od[:2000]]; ten=f[W.TEN['3+ different, 50% max'](L,od,None)]; p=W.plan(dict(L=L,fin=f,i=i),od,np.random.default_rng((i,sd)),'3+ different, 50% max',30,200,500); out.append([(k<=.1).mean()-(f<=.1).mean(),(k<=.1).mean(),(k<=.01).mean(),(ten<=.1).mean(),(ten<=.01).mean(),p[1],p[2]])
    return out
if __name__=='__main__':
    ex=sys.argv[1]=='exam'; D=int(sys.argv[2]) if len(sys.argv)>2 else 6
    with Pool(4) as q:
        if ex: O=S.load(); S.proj(O); Q.soften(O,q.map(Q.prep,[(o,i) for i,o in enumerate(O)],chunksize=3)); J=[(i,o,D) for i,o in enumerate(O) if o['year']>=2025]
        else: J=[(i,o,D) for i,o in enumerate(C.B.slates())]
        A=np.array(q.map(one,J,chunksize=1))
    n=len(A); w=A.mean(1); I=np.random.default_rng(0).integers(0,n,(4000,n)); print(n,'slates,',D,'fresh draws of the bank'); y=np.array([j[1]['year'] for j in J])
    for k,l in enumerate(['kept minus bank, top 10%','kept, top 10%','kept, top 1%','the ten, top 10%','the ten, top 1%','money, top 10%','money, top 1%']): b=w[I,k].mean(1); print(f'  {l:26}{100*w[:,k].mean():6.2f}% [{100*np.percentile(b,5):.2f}, {100*np.percentile(b,95):.2f}]   single draws {100*A[:,:,k].mean(0).min():.1f} to {100*A[:,:,k].mean(0).max():.1f}')
    if ex: print('  money, top 10% by year',{int(v):round(100*w[y==v,5].mean(),1) for v in (2025,2026)})
