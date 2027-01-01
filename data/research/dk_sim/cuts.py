"""The cut, popular golfers and winning lineups: what really happened on 204 past slates. Field = lineups matching real ownership, graded with real points."""
import sim as S,numpy as np
from multiprocessing import Pool
def one(a):
    o,s=a; rng=np.random.default_rng(s); F=S.field(o['own'],o['sal'],8000,rng); p=o['pts'][F].sum(1); k=o['cut'][F].sum(1); r=np.argsort(np.argsort(-p))/len(p); t=np.argsort(-o['own']); c=o['cut']
    top=[(k[r<q]==j).mean() for q in (1,.2,.1,.01,.001) for j in (6,5,4,3)]; w=[(r[k==j]<q).mean() if (k==j).any() else np.nan for j in (6,5,4) for q in (.2,.01)]
    return top,w,(k==6).mean(),(~c[t[:5]]).sum(),(1-o['pc'][t[:5]]).sum(),(~c[t[:10]]).sum(),(1-o['pc'][t[:10]]).sum(),np.c_[o['own'],o['pc'],c,o['pts'],np.argsort(np.argsort(-o['own']))]
if __name__=='__main__':
    O=S.load()
    with Pool(4) as q: X=q.map(one,[(o,i) for i,o in enumerate(O)])
    T=np.array([x[0] for x in X]).mean(0).reshape(5,4); print('how many of six made the cut      6/6    5/6    4/6    3/6')
    for n,r in zip(('whole field','top 20%','top 10%','top 1%','top 0.1%'),T): print(f'  {n:28}'+''.join(f'{v:7.0%}' for v in r))
    W=np.nanmean([x[1] for x in X],0).reshape(3,2); print('a field lineup with 6/6, 5/6, 4/6 finishes top 20%:',W[:,0].round(3),' top 1%:',W[:,1].round(3))
    A=np.array([x[2:7] for x in X],float); print('\nshare of field with 6/6: average %.1f%%, tenth-lowest week %.1f%%, tenth-highest %.1f%%'%(100*A[:,0].mean(),*np.percentile(100*A[:,0],[10,90])))
    D=np.concatenate([x[7] for x in X])
    print('\nmost popular golfers: missed the cut, Data Golf expected')
    for a,b in ((0,1),(0,3),(0,5),(5,10),(10,20),(20,40)): q=D[(D[:,4]>=a)&(D[:,4]<b)]; print(f'  rank {a+1:2}-{b:2}: own {q[:,0].mean():.0%}, missed {1-q[:,2].mean():.1%}, expected {1-q[:,1].mean():.1%}, busted (missed or under 50 pts) {(q[:,3]<50).mean():.0%}')
    print('of the 5 most popular, number missing the cut by week (0..5):',(np.bincount(A[:,1].astype(int),minlength=6)/len(A)).round(2)); print('of the 10 most popular: average',A[:,3].mean().round(2),'expected',A[:,4].mean().round(2),'| spread real',A[:,3].std().round(2),'if independent',np.sqrt(np.mean([(x[7][x[7][:,4]<10][:,1]*(1-x[7][x[7][:,4]<10][:,1])).sum() for x in X])+A[:,4].var()).round(2))
    print('same Data Golf cut odds, more vs less owned half:'); 
    for l,h in ((.5,.6),(.6,.7),(.7,.8),(.8,1)): q=D[(D[:,1]>=l)&(D[:,1]<h)]; m=np.median(q[:,0]); print(f'  {l:.0%}-{h:.0%}: more owned {q[q[:,0]>m,2].mean():.1%}, less owned {q[q[:,0]<=m,2].mean():.1%} ({len(q)})')
    print('\nweeks by how many of the 5 most popular missed: field 6/6 share',{k:f'{A[A[:,1]==k,0].mean():.1%} ({(A[:,1]==k).sum()} weeks)' for k in range(5)})
