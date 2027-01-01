"""Pick the 20 as a group: each next lineup is the one that adds the most simulated tournaments where at least one of ours is top 1%. Against picking by projection. Same slates, field and grading as portfolio.py."""
import sim as S,portfolio as P,numpy as np,sys
from multiprocessing import Pool
def group(hit,p,H,cap):
    alive=np.ones(len(H),bool); use=np.zeros(H.shape[1]); mx=max(1,round(cap*P.NL)); left=np.ones(len(hit),np.float32); out=[]; tie=(p-p.mean())/p.std()
    for _ in range(P.NL):
        g=left@hit+.5*tie; i=np.argmax(np.where(alive,g,-1e9)); out.append(i); alive[i]=False; left*=np.where(hit[:,i]>0,.25,1); use+=H[i]; f=use>=mx   # a tournament already covered still counts a quarter
        if f.any(): alive&=H[:,f].sum(1)==0
    return out
def one(a):
    o,s=a; rng=np.random.default_rng(s); n=len(o['x']); sal,own,pr=o['sal'],o['own'],o['proj']; guess=own*np.exp(rng.normal(0,.3,n)); guess*=6/guess.sum()
    C=np.unique(np.sort(np.r_[S.draw(P.tilt(pr,sal,5.5),sal,12000,rng,48500),S.draw(P.tilt(pr,sal,11.),sal,12000,rng,48500)],1),axis=0); j=np.argsort(-pr[C].sum(1)); C=C[np.r_[j[:3000],rng.choice(j[3000:],1500,replace=False)]]; p=pr[C].sum(1); H=P.inc(C,n)
    Q=S.points(o,1500,rng)[0].astype(np.float32); line=np.quantile(Q@P.inc(S.field(guess,sal,2500,rng),n).T,.99,axis=1); hit=(Q@H.T>=line[:,None]).astype(np.float32); hr=hit.mean(0)
    R=np.sort(o['pts'][S.field(own,sal,P.NF,rng)].sum(1)); out=[]
    for pk in (P.pick(H,p,.5),P.pick(H,p,.3),group(hit,p,H,1.),group(hit,p,H,.5),group(hit,p,H,.3)):
        l=C[pk]; q=1-np.searchsorted(R,o['pts'][l].sum(1),'right')/P.NF; out.append([(q<.01).mean(),(q<.1).mean(),(q<.2).mean(),q.mean(),(q<.01).any(),(q<.1).any(),(o['cut'][l].sum(1)==6).any(),len(np.unique(l)),np.bincount(l.ravel()).max()/len(l),(hit[:,pk].max(1)>0).mean()])
    return out,(~o['cut'][np.argsort(-own)[:5]]).sum()
if __name__=='__main__':
    O=S.load(); S.proj(O)
    with Pool(4) as q: X=q.map(one,[(o,500+i) for i,o in enumerate(O)],chunksize=2)
    A=np.array([x[0] for x in X],float); Y=np.array([x[1] for x in X]); I=np.random.default_rng(1).integers(0,len(A),(3000,len(A))); N=['projection, 50% cap','projection, 30% cap','as a group, no cap','as a group, 50% cap','as a group, 30% cap']
    print(f'{"":24}lineups top 1%  top 10%  top 20%  avg finish | weeks with a top 1%, a top 10%, a 6/6 | golfers, most used | sim said weeks with a top 1%')
    for i,r in enumerate(N): m=A[:,i].mean(0); print(f'{r:24}{m[0]:10.2%}{m[1]:12.1%}{m[2]:9.1%}{m[3]:10.1%}   |{m[4]:10.0%}{m[5]:12.0%}{m[6]:10.0%}       |{m[7]:6.0f}{m[8]:10.0%} |{m[9]:8.0%}')
    print('\nminus projection 50% cap, 90% ranges')
    for i in range(1,5):
        print(f'  {N[i]:24}',' | '.join(f'{l} {100*(A[:,i,k]-A[:,0,k]).mean():+.1f} [{np.percentile(100*(A[:,i,k]-A[:,0,k])[I].mean(1),5):+.1f}, {np.percentile(100*(A[:,i,k]-A[:,0,k])[I].mean(1),95):+.1f}]' for k,l in ((0,'top 1%'),(1,'top 10%'),(4,'weeks with a top 1%'),(5,'weeks with a top 10%'),(6,'weeks with a 6/6'))))
    print('\nweeks with a top 1% / a top 10% / a 6/6, when 0-1 of five most popular missed, then 2+')
    for i,r in enumerate(N): print(f'  {r:24}',' | '.join(' '.join(f'{A[g,i,k].mean():5.0%}' for k in (4,5,6)) for g in (Y<2,Y>=2)))
