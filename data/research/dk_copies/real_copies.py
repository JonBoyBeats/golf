"""Real copies against the predicted chance, college and NBA contests. Copies = other people with the same lineup (one person's repeats count once)."""
import pickle,sys,numpy as np; sys.path.insert(0,'/home/user/golf/data/research/dk_field')
import density as D
from multiprocessing import Pool
SP='/tmp/claude-0/s/081726653978/scratchpad/'; E=np.array([0,49000,49300,49500,49600,49700,49800,49900,50000]); band=lambda s:np.searchsorted(E,s,'right')-1
def one(x):
    R=x['R']; n=len(x['sal']); own=np.bincount(R.ravel(),minlength=n)/len(R); S=x['sal'][R].sum(1); sh=np.bincount(band(S),minlength=9)/len(R); cls=None
    if x['sp']=='cbb': G=np.array(['G' in p for p in x['pos']]); F=np.array(['F' in p or 'C' in p for p in x['pos']]); cls=np.where(G&F,2,np.where(G,0,1))
    g,u,z,miss=D.fit(own,x['sal'],8,band,sh,cls,it=30); lp=g[R].sum(1)+u[band(S)]-z; L=np.sort(R,1); _,inv=np.unique(L,axis=0,return_inverse=True); inv=inv.ravel(); us=np.unique(np.array(x['user']),return_inverse=True)[1]; pair=np.unique(np.c_[inv,us],axis=0); nu=np.bincount(pair[:,0],minlength=inv.max()+1); N=len(np.unique(us)); P=x['proj'][R].sum(1)
    return dict(sp=x['sp'],slate=x['slate'],N=x['n'],users=N,lp=lp,others=nu[inv]-1,proj=(P-P.mean())/max(P.std(),1e-6),left=50000-S,own=own[R].sum(1),miss=miss)
if __name__=='__main__':
    X=pickle.load(open(SP+'rf.pkl','rb')); by={}
    for x in X: by.setdefault(x['slate']+x['sp'],[]).append(x)
    X=[y for v in by.values() for y in sorted(v,key=lambda x:-x['n'])[:2]]
    with Pool(4) as q: Z=q.map(one,X,chunksize=1)
    pickle.dump(Z,open(SP+'copies.pkl','wb'))
    for sp in ('cbb','nba'):
        Y=[z for z in Z if z['sp']==sp]; lam=np.concatenate([(z['N']-1)*np.exp(z['lp']) for z in Y]); o=np.concatenate([z['others'] for z in Y]); print(sp,len(Y),'contests, worst ownership miss %.3f'%max(z['miss'] for z in Y),'| entries with at least one other person on it %.0f%%'%(100*(o>0).mean()),'| average others: real %.2f, simplest public %.2f'%(o.mean(),lam.mean()))
        q=np.quantile(lam,[.2,.4,.6,.8]); b=np.searchsorted(q,lam); print('   by predicted fifth: predicted',[round(lam[b==j].mean(),3) for j in range(5)],'real',[round(o[b==j].mean(),3) for j in range(5)])
