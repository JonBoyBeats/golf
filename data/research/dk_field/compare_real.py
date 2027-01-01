import pickle,sys,numpy as np,field as F
from multiprocessing import Pool
QS=(.5,.2,.1,.01,.001); E=np.array([0,49000,49300,49500,49600,49700,49800,49900,50000])
def dup(L): u,c=np.unique(np.sort(L,1),axis=0,return_counts=True); return c[c>1].sum()/len(L)
def one(a):
    x,s,sp=a; rng=np.random.default_rng(s); R=x['R']; n=len(x['sal']); own=np.bincount(R.ravel(),minlength=n)/len(R); leg=(F.legal_cbb if x['sp']=='cbb' else F.legal_nba)(x['pos']); S=x['pts'][R].sum(1); line=lambda v:np.quantile(v,[1-q for q in QS]); out=[]
    rl=line(S); rs=(x['sal'][R].sum(1).mean(),x['proj'][R].sum(1).std(),(own[R].sum(1)).std(),S.std())
    sims={}; m=min(len(R),20000); rd=dup(R[:] if len(R)<=m else R[rng.choice(len(R),m,replace=False)])
    sims['random, same ownership']=F.build(own,x['sal'],20000,rng,skip_salary=True); sims['+ legal, $48,800+ (old golf way)']=F.build(own,x['sal'],20000,rng,lo=48800,legal=leg); sims['+ spend salary like real people']=F.build(own,x['sal'],20000,rng,spend=(E,sp),legal=leg)
    for lam in (.25,): sims[f'+ chalk and contrarian crowds {lam}']=F.build(own,x['sal'],20000,rng,spend=(E,sp),legal=leg,extra=F.crowd(own,lam))
    for k,(L,ess) in sims.items(): v=x['pts'][L].sum(1); out.append([*(line(v)/rl-1),v.std()/S.std()-1,x['proj'][L].sum(1).std()/rs[1]-1,own[L].sum(1).std()/rs[2]-1,np.abs(np.bincount(L.ravel(),minlength=n)/len(L)-own).max(),ess,x['sal'][L].sum(1).mean()-rs[0],dup(L[:m])-rd])
    return list(sims),out
if __name__=='__main__':
    X=pickle.load(open(sys.argv[1],'rb')); by={}
    for x in X: by.setdefault(x['slate']+x['sp'],[]).append(x)
    import golf_field as G
    X=[y for v in by.values() for y in sorted(v,key=lambda x:-x['n'])[:2]]          # two biggest contests a slate
    sh={sp:np.mean([np.histogram(x['sal'][x['R']].sum(1),np.r_[E,50001])[0]/len(x['R']) for x in X if x['sp']==sp],0) for sp in ('cbb','nba')}; print('real spend shares',{k:v.round(3) for k,v in sh.items()})
    with Pool(4) as q: Z=q.map(one,[(x,i,G.spend_for((np.bincount(x['R'].ravel(),minlength=len(x['sal']))/len(x['R'])*x['sal']).sum(),sh['nba' if x['sp']=='cbb' else 'cbb'])) for i,x in enumerate(X)],chunksize=2)
    A=np.array([z[1] for z in Z]); sp=np.array([x['sp'] for x in X])
    for s in ('cbb','nba'):
        print(f'\n{s}: {(sp==s).sum()} contests. Simulated minus real score line, average (typical size of miss)'); print(f'{"":36}'+''.join(f'{"top "+format(q,".1%"):>15}' for q in QS)+'   score spread  proj spread  own-total spread  worst own miss  usable  salary  copied (sim-real)')
        for i,k in enumerate(Z[0][0]): a=A[sp==s,i]; print(f'{k:36}'+''.join(f'{a[:,j].mean():+8.1%} ({abs(a[:,j]).mean():.1%})' for j in range(5))+f'{a[:,5].mean():+13.0%}{a[:,6].mean():+13.0%}{a[:,7].mean():+18.0%}{a[:,8].mean():15.1%}{a[:,9].mean():8.0f}{a[:,10].mean():+8.0f}{a[:,11].mean():+12.0%}')
