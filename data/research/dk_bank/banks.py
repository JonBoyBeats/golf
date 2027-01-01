"""Six ways to build a bank, graded on real results. usage: banks.py tune|confirm type type ..."""
import sys,pickle,os; sys.path.insert(0,'/home/user/golf/data/research/dk_field')
import odds as Q,numpy as np
from multiprocessing import Pool
G=Q.G; S=Q.S; F=G.F; SIZES=(10000,20000,50000); CACHE='/tmp/claude-0/s/081726653978/scratchpad/soft.pkl'
def uniq(L,N):                                             # different lineups only, in the order drawn
    L=np.sort(L,1); _,i=np.unique(L@(200**np.arange(6)),return_index=True); return L[np.sort(i)][:N]
def tilt(v,sal,d,total=49600): return F.level(np.exp((v-v.max())/d),sal,6,total)
def multi(V,sal,d,per,N,rng,lo=48500,cand=None,total=49600,best=True):       # one row of V = one scenario; take `per` lineups from each
    out=[]; got=0; cand=cand or per*8; B=max(1,int(6e6/(cand*V.shape[1])))
    for a in range(0,len(V),B):
        v=V[a:a+B]; w=np.exp((v-v.max(1,keepdims=True))/d); z=(sal-sal.mean())/1000; lo_=np.full((len(v),1),-6.); hi_=-lo_
        for _ in range(22): m=(lo_+hi_)/2; u=w*np.exp(m*z); big=(u@sal)[:,None]/u.sum(1,keepdims=True)*6>total; hi_=np.where(big,m,hi_); lo_=np.where(big,lo_,m)
        g=rng.standard_exponential((len(v),cand,V.shape[1]),dtype=np.float32)/np.maximum(u,1e-12)[:,None].astype(np.float32); l=np.argpartition(g,6,2)[:,:,:6]; s=sal[l].sum(2); ok=(s>=lo)&(s<=50000)
        sc=np.take_along_axis(np.broadcast_to(v[:,None],g.shape),l,2).sum(2) if best else rng.random(s.shape); sc=np.where(ok,sc,-1e9); i=np.argsort(-sc,1)[:,:per]; k=np.take_along_axis(ok,i,1); L=np.take_along_axis(l,i[:,:,None],1)[k]; out.append(L); got+=len(L)
        if got>N*1.5: break
    return uniq(np.concatenate(out),N)
def make(kind,o,guess,rng,N):
    p,sal=o['proj'],o['sal']; n=len(p); name,*a=kind.split(':'); a=[float(x) for x in a]
    if name=='plain': return uniq(F.draw(tilt(p,sal,a[0] if a else 5.),sal,6,int(N*1.1),rng,48500),N)
    if name=='public': w=np.clip(guess,1e-4,.9); return uniq(F.draw(F.level(w/(1-w),sal,6,49700),sal,6,int(N*1.6),rng,48000,tries=90),N)
    if name in('popular','studs'):
        t=np.argsort(-guess)[:8] if name=='popular' else np.argsort(-o['x'])[:6]; miss=1-o['pc'][t]; V=np.tile(p,(1000,1))
        for r in V: k=1 if name=='popular' else rng.integers(2,4); r[rng.choice(t,k,replace=False,p=miss/miss.sum())]-=200
        return multi(V,sal,5.,150,N,rng,cand=420,best=False)
    if name=='shapes':
        L=uniq(np.concatenate([F.draw(tilt(p,sal,5.),sal,6,int(N*1.3),rng,48500),F.draw(tilt(np.where((sal>=10000)|(sal<7000),p-200,p),sal,5.),sal,6,int(N*.25),rng,48500)]),10**7); rng.shuffle(L); s=sal[L]; hi=(s>=10000).sum(1); lw=(s<7000).sum(1); c=np.where((hi>=2)&(lw>=1),0,np.where((hi==0)&(lw==0),1,2)); i=np.concatenate([np.flatnonzero(c==j)[:int(N*f)] for j,f in enumerate((.09,.18,.73))]); rng.shuffle(i); return L[i]
    if name in('lean','leanweeks','leanpopular','leanstuds'):                        # start from projected ownership, lean to golfers we like more than their salary says; leanweeks also lets each simulated week's luck in
        w=np.clip(guess,3e-4,.9); z=np.c_[np.ones(n),sal]; e=p-z@np.linalg.lstsq(z*np.sqrt(w)[:,None],p*np.sqrt(w),rcond=None)[0]; v=np.log(w/(1-w))+e/a[0]
        if name=='lean': return uniq(F.draw(F.level(np.exp(v),sal,6,49700),sal,6,int(N*1.6),rng,48300,tries=90),N)
        if name in('leanpopular','leanstuds'):
            t=np.argsort(-guess)[:8] if name=='leanpopular' else np.argsort(-o['x'])[:6]; miss=1-o['pc'][t]; V=np.tile(v,(1000,1))
            for r in V: r[rng.choice(t,1 if name=='leanpopular' else rng.integers(2,4),replace=False,p=miss/miss.sum())]-=40
            return multi(V,sal,1.,150,N,rng,lo=48300,cand=420,total=49700,best=False)
        per=int(a[2]); W=S.points(o,int(N*1.7/per)+1,rng)[0]; return multi((v+(W-W.mean(0))/a[1]).astype(np.float32),sal,1.,per,N,rng,lo=48300,cand=max(per*6,60),total=49700,best=False)
    if name=='plainfull': return uniq(F.draw(tilt(p,sal,5.,49750),sal,6,int(N*1.2),rng,48500),N)
    if name=='tourney':                                    # luck 1 = points exactly as that simulated week played out; per = lineups kept from each week
        luck,d,per=a; W=S.points(o,int(N*1.7/per)+1,rng)[0]; mu=W.mean(0); return multi((p+luck*(W-mu)).astype(np.float32),sal,d,int(per),N,rng,cand=int(max(per*6,60)))
def grade(b,o,T,line,n):
    H=np.zeros((len(b),n),np.float32); H[np.arange(len(b))[:,None],b]=1; m=T@H.T; s=o['pts'][b].sum(1); out=[]
    for N in SIZES: h=m[:,:N].max(1); out.append([(h>=5).mean(),(h>=6).mean(),(s[:N]>line[0]).sum(),(s[:N]>line[1]).mean(),(s[:N]>line[0]).any()])
    z=o['sal'][b]; hi=(z>=10000).sum(1); lw=(z<7000).sum(1); return out,[((hi>=2)&(lw>=1)).mean(),((hi==0)&(lw==0)).mean(),len(b)]
def one(a):
    i,o,kinds=a; rng=np.random.default_rng(i); n=len(o['sal']); L=G.golf(o['own'],o['sal'],10000,rng)[0]; U=uniq(L,10**6); sc=o['pts'][U].sum(1); T=np.zeros((10,n),np.float32); T[np.arange(10)[:,None],U[np.argsort(-sc)[:10]]]=1; line=np.quantile(o['pts'][L].sum(1),[.999,.99]); guess=o['own']*np.exp(rng.normal(0,float(os.environ.get('OWNERR',.3)),n)); guess*=6/guess.sum(); r=[]
    for j,k in enumerate(kinds):
        g=np.random.default_rng((i,j+1,77)); parts=k.split('+')
        if len(parts)==1: b=make(k,o,guess,g,SIZES[-1])
        else: B=[make(x,o,guess,g,int(SIZES[-1]/len(parts)*1.15)) for x in parts]; m=min(map(len,B)); b=uniq(np.stack([x[:m] for x in B],1).reshape(-1,6),SIZES[-1])
        r.append(grade(b,o,T,line,n))
    return r
def slates():
    if os.path.exists(CACHE): return pickle.load(open(CACHE,'rb'))
    O=S.load(); S.proj(O); O=[o for o in O if o['year']<2025]
    with Pool(4) as q: Q.soften(O,q.map(Q.prep,[(o,i) for i,o in enumerate(O)],chunksize=3))
    pickle.dump(O,open(CACHE,'wb')); return O
def report(K,X):
    A=np.array([[y[0] for y in x] for x in X],float); Z=np.array([[y[1] for y in x] for x in X],float).mean(0); I=np.random.default_rng(0).integers(0,len(A),(3000,len(A))); print(len(A),'slates. Each cell: 10,000 / 20,000 / 50,000 lineups'); print(f'{"type":34}{"5 of 6 match":>20}{"all 6 (50k)":>13}{"beat top 0.1% line, count":>28}{"weeks with one":>18}{"top 1% rate":>13}   stars  balanced   lineups')
    for j,k in enumerate(K): a=A[:,j].mean(0); print(f'{k:34}'+f'{a[0,0]:8.1%}{a[1,0]:6.0%}{a[2,0]:6.0%}{a[2,1]:13.2%}{a[0,2]:12.1f}{a[1,2]:8.1f}{a[2,2]:8.1f}{a[0,4]:8.0%}{a[1,4]:5.0%}{a[2,4]:5.0%}{a[2,3]:13.2%}{Z[j,0]:8.0%}{Z[j,1]:10.0%}{Z[j,2]:10.0f}')
    print(f'\nminus {K[0]}, 90% range')
    for j in range(1,len(K)):
        D=A[:,j]-A[:,0]; r=lambda s,m,f:f'{f*D[:,s,m].mean():+.1f} [{f*np.percentile(D[I,s,m].mean(1),5):+.1f}, {f*np.percentile(D[I,s,m].mean(1),95):+.1f}]'; print(f'  {K[j]:34}5 of 6: 10k {r(0,0,100)}, 20k {r(1,0,100)}, 50k {r(2,0,100)} | beat top 0.1% line, 50k {r(2,2,1)}')
if __name__=='__main__':
    O=slates(); h={'tune':0,'confirm':1}[sys.argv[1]]; K=sys.argv[2:]; J=[(i,o,K) for i,o in enumerate(O) if i%2==h]; J=J[::int(os.environ.get('EVERY',1))]
    with Pool(4) as q: X=q.map(one,J,chunksize=1)
    report(K,X)
    if 'public' in K[1:]: print('\nsame results, compared with the public-style bank'); j=K.index('public'); o=[j]+[i for i in range(len(K)) if i!=j]; report([K[i] for i in o],[[x[i] for i in o] for x in X])
    b=np.array([(~o['cut'][np.argsort(-o['own'])[:5]]).sum() for _,o,_ in J]); print('\nonly the weeks when two or more of the five most popular missed'); report(K,[x for x,m in zip(X,b) if m>=2])
