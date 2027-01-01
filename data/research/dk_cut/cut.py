"""The cut: rank a layered bank with what we would know before lock, keep the best, grade on real results. usage: cut.py tune|confirm [bank size]"""
import sys,os; sys.path[:0]=['/home/user/golf/data/research/dk_bank','/home/user/golf/data/research/dk_field','/home/user/golf/data/research/dk_sim']
import banks as B,portfolio as PF,numpy as np
from multiprocessing import Pool
G=B.G; S=B.S; NS=3000; KEEP=(5000,2000,500,100)
LAY=(('leanweeks:10:60:10',.5),('tourney:.25:4:5',1/3),('leanpopular:10',1/12),('leanstuds:10',1/12)); TAG=['lean + weeks','own numbers + weeks','popular misses','studs miss']
LV=np.array([.78,.9,.95,.98,.99,.995,.999]); _r=(1-np.r_[LV,1.])*PF.PAY.size; _m=np.array([PF.PAY[int(round(b)):max(int(round(a)),int(round(b))+1)].mean() for a,b in zip(_r,_r[1:])]); STEP=np.diff(np.r_[0,_m])      # average payout in each band of finish, as steps
RANK=['projection','chance of 6/6','sim: top 10%','sim: top 1%','sim: top 0.1%','sim: payout','Data Golf alone: top 1%','market alone: top 1%','must look good to both','average of both','sim top 10% + projection']
key=lambda L:np.sort(L,1)@(200**np.arange(6))
def layered(o,guess,i,N):
    out=[];tag=[];seen=np.array([],np.int64)
    for j,(k,f) in enumerate(LAY):
        m=int(round(N*f)); L=B.make(k,o,guess,np.random.default_rng((i,3,j)),m+2000); h=key(L); ok=~np.isin(h,seen); L,h=L[ok][:m],h[ok][:m]; out.append(L); tag+= [j]*len(L); seen=np.r_[seen,h]
    return np.concatenate(out),np.array(tag)
def inc(L,n): H=np.zeros((len(L),n),np.float32); H[np.arange(len(L))[:,None],L]=1; return H
rk=lambda v:np.argsort(np.argsort(v))/len(v)
def scores(o,guess,L,F,i,full=True):                       # what the sim says about every lineup
    n=len(o['sal']); H=inc(L,n); HF=inc(F,n); q=np.sqrt(np.clip(guess,5e-4,None)); Z=np.c_[np.ones(n),o['sal']/1000,np.log(np.clip(guess,5e-4,None))]; xm=Z@np.linalg.lstsq(Z*q[:,None],o['x0']*q,rcond=None)[0]
    def run(x):
        P=S.points({**o,'x':x},NS,np.random.default_rng((i,5)))[0].astype(np.float32); ln=np.quantile(P@HF.T,LV,axis=1).astype(np.float32); c=P@H.T; return np.array([(c>v[:,None]).mean(0) for v in ln]),c,ln
    a,c,ln=run(o['x']); d=run(o['x0'])[0]; m=run(xm)[0]; pr=o['proj'][L].sum(1); tie=1e-6*rk(pr)
    V=[pr,np.log(np.clip(o['pc'],.02,1))[L].sum(1),a[1]+tie,a[4]+tie,a[6]+tie,STEP@a+tie,d[4]+tie,m[4]+tie,np.minimum(rk(d[4]+tie),rk(m[4]+tie)),rk(d[4])+rk(m[4]),rk(a[1])+rk(pr)]
    return V,c,ln,a
def setup(i,o,N):
    rng=np.random.default_rng((i,1)); R=G.golf(o['own'],o['sal'],10000,rng)[0]; n=len(o['sal']); guess=o['own']*np.exp(np.random.default_rng((i,2)).normal(0,.3,n)); guess*=6/guess.sum(); L,t=layered(o,guess,i,N); F=G.golf(guess,o['sal'],6000,np.random.default_rng((i,4)))[0]; r=np.sort(o['pts'][R].sum(1)); s=o['pts'][L].sum(1); fin=1-np.searchsorted(r,s,'left')/len(r)
    return guess,L,t,F,fin
def group(hit,val,H,cap,NL=20):
    alive=np.ones(len(H),bool); use=np.zeros(H.shape[1]); left=np.ones(len(hit),np.float32); out=[]; tie=.5*(val-val.mean())/val.std()
    for _ in range(NL):
        k=int(np.argmax(np.where(alive,left@hit+tie,-1e9))); out.append(k); alive[k]=False; left*=np.where(hit[:,k]>0,.25,1); use+=H[k]; f=use>=max(1,round(cap*NL))
        if f.any(): alive&=H[:,f].sum(1)==0
    return out
Q=(.01,.1,.001)
def one(a):
    i,o,N=a; g,L,t,F,fin=setup(i,o,N); V,c,ln,_=scores(o,g,L,F,i); rate=lambda f:[(f<=q).mean() for q in Q]+[f.mean()]; out=[]
    for v in V: od=np.argsort(-v); out.append([rate(fin[od[:k]]) for k in KEEP])
    lay=[]; best=np.argsort(-V[10])[:2000]
    for j in range(4): z=best[t[best]==j]; lay.append([len(z)/2000,(t==j).mean(),*(rate(fin[z])[:3] if len(z) else [np.nan]*3),*rate(fin[t==j])[:3]])
    K=best; H=inc(L[K],len(o['sal'])); hit=(c[:,K]>=ln[4][:,None]).astype(np.float32); val=V[10][K]; rng=np.random.default_rng((i,6)); fk=fin[K]; pk=[PFp(H,val,.5),PFp(H,val,.3),PFp(H,V[0][K],.5),group(hit,val,H,.5),group(hit,val,H,.3),list(rng.choice(len(K),20,replace=False))]
    fin20=[[(fk[p]<=.01).mean(),(fk[p]<=.1).mean(),(fk[p]<=.01).any(),(fk[p]<=.1).any(),(H[p].sum(0)>0).sum()] for p in pk]
    return rate(fin),out,lay,fin20
def PFp(H,val,cap): PF.NL=20; return PF.pick(H,val,cap)
NM=['by rank, 50% max','by rank, 30% max','by projection, 50% max','as a group, 50% max','as a group, 30% max','random from kept']
def report(X):
    import warnings; warnings.filterwarnings('ignore')
    base=np.array([x[0] for x in X]); A=np.array([x[1] for x in X]); n=len(X); I=np.random.default_rng(0).integers(0,n,(3000,n)); ci=lambda d:f'{100*d.mean():+.2f} [{100*np.percentile(d[I].mean(1),5):+.2f}, {100*np.percentile(d[I].mean(1),95):+.2f}]'
    print(f'{n} slates. Whole bank (= a random draw): top 1% {base[:,0].mean():.2%}, top 10% {base[:,1].mean():.1%}, top 0.1% {base[:,2].mean():.3%}, average finish {base[:,3].mean():.1%}\n'); print(f'{"kept lineups, ranked by":30}'+''.join(f'{"keep "+format(k,","):>22}' for k in KEEP)+'     (top 1% / top 10% / top 0.1%)')
    for j,r in enumerate(RANK): print(f'{r:30}'+''.join(f'{A[:,j,k,0].mean():8.2%}{A[:,j,k,1].mean():7.1%}{A[:,j,k,2].mean():7.2%}' for k in range(4)))
    print('\nkeep 2,000: minus random | minus projection, top 1% rate in points; then top 10% minus random; weeks better than random')
    for j,r in enumerate(RANK): d=A[:,j,1,0]-base[:,0]; print(f'{r:30}{ci(d):28} | {ci(A[:,j,1,0]-A[:,0,1,0]):28} | {ci(A[:,j,1,1]-base[:,1]):28} | {(d>0).mean():.0%}')
    print('two-source rule minus the same ranking on the blend (top 1%): top 1%',ci(A[:,8,1,0]-A[:,3,1,0]),'| top 10%',ci(A[:,8,1,1]-A[:,3,1,1]))
    th=(base*30-A[:,10,1]*2)/28 if len(sys.argv)<3 else base; print('kept 2,000 minus the thrown away, chosen rule: top 1%',ci(A[:,10,1,0]-th[:,0]),'| top 10%',ci(A[:,10,1,1]-th[:,1]))
    np.save('/tmp/claude-0/s/081726653978/scratchpad/cut_%s_%s.npy'%(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else 30000),A[:,10])
    M=np.array([x[2] for x in X]); M=np.nanmean(M,0); print('\nlayers, kept 2,000 by sim top 10% + projection: share of kept (share of bank) | kept top 1%, 10%, 0.1% | whole layer'); [print(f'  {TAG[j]:22}{m[0]:5.0%} ({m[1]:.0%}) | {m[2]:.2%} {m[3]:.1%} {m[4]:.3%} | {m[5]:.2%} {m[6]:.1%} {m[7]:.3%}') for j,m in enumerate(M)]
    P=np.array([x[3] for x in X],float); m=P.mean(0); print('\nfinal 20 from the kept 2,000: lineups top 1%, top 10% | weeks with a top 1%, a top 10% | golfers'); [print(f'  {r:26}{m[j,0]:.2%} {m[j,1]:.1%} | {m[j,2]:.0%} {m[j,3]:.0%} | {m[j,4]:.0f}') for j,r in enumerate(NM)]
    print('  minus by rank, 50% max: weeks with a top 1%, weeks with a top 10%, lineups top 10%'); [print(f'  {r:26}{ci(P[:,j,2]-P[:,0,2])} | {ci(P[:,j,3]-P[:,0,3])} | {ci(P[:,j,1]-P[:,0,1])}') for j,r in enumerate(NM) if j]
if __name__=='__main__':
    O=B.slates(); h={'tune':0,'confirm':1}[sys.argv[1]]; N=int(sys.argv[2]) if len(sys.argv)>2 else 30000; J=[(i,o,N) for i,o in enumerate(O) if i%2==h][::int(os.environ.get('EVERY',1))]
    with Pool(4) as q: report(q.map(one,J,chunksize=1))
