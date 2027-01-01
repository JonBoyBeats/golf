"""How much does wrong ownership move the field? Every second 2020 to 2024 slate, same tournaments, ownership off by 10%, 30%, 50%."""
import odds as Q,numpy as np
from multiprocessing import Pool
G=Q.G; S=Q.S; ERR=(0,.1,.3,.5); rk=lambda v:np.argsort(np.argsort(v)).astype(float)
def one(a):
    o,s=a; rng=np.random.default_rng(s); n=len(o['sal']); P=S.points(o,800,rng)[0].astype(np.float32); out=[]; inc=lambda L:np.eye(n,dtype=np.float32)[L].sum(1); base=None
    for j,e in enumerate((0,)+ERR):                        # first two: the same true ownership drawn twice, to show pure sampling noise
        w=o['own']*np.exp(rng.normal(0,e,n)); w=np.minimum(w*6/w.sum(),.9); w*=6/w.sum(); L=G.golf(w,o['sal'],6000,rng)[0]
        if base is None: C=L[rng.choice(6000,1000,replace=False)]; CP=P@inc(C).T
        ln=np.quantile(P@inc(L).T,[.9,.99],axis=1); ch=[(CP>v[:,None]).mean(0) for v in ln]; ac=np.quantile(o['pts'][L].sum(1),[.9,.99]); cur=(ln,ch,ac)
        if base is None: base=cur; continue
        out.append([(np.abs(ln-base[0])/base[0])[0].mean(),(np.abs(ln-base[0])/base[0])[1].mean(),abs(ac[0]/base[2][0]-1),abs(ac[1]/base[2][1]-1),np.corrcoef(rk(ch[0]),rk(base[1][0]))[0,1],np.corrcoef(rk(ch[1]),rk(base[1][1]))[0,1]])
    return out
if __name__=='__main__':
    O=S.load(); S.proj(O); O=[o for o in O if o['year']<2025]
    with Pool(4) as q: Q.soften(O,q.map(Q.prep,[(o,i) for i,o in enumerate(O)],chunksize=3)); A=np.array(q.map(one,[(o,i) for i,o in enumerate(O)][::2],chunksize=2))
    print(len(A),'slates\nownership off by | top 10% line moves, top 1% line moves (simulated) | same on real results | does the lineup order hold? top 10%, top 1% (1.00 = identical)')
    for e,r in zip(ERR,A.mean(0)): print(f'{e:10.0%}       | {r[0]:.1%}  {r[1]:.1%} | {r[2]:.1%}  {r[3]:.1%} | {r[4]:.3f}  {r[5]:.3f}')
