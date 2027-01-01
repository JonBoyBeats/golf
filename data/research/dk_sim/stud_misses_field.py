"""When the most popular golfers miss, how much easier is the contest for lineups without them? Simulated field, 1,200 tournaments a slate. Also the gain to other studs in weeks with one dominant favorite."""
import sim as S,numpy as np
from multiprocessing import Pool
def one(a):
    o,s=a; rng=np.random.default_rng(s); n=len(o['x']); F=S.field(o['own'],o['sal'],4000,rng); P,mk,rk=S.points(o,1200,rng); H=np.zeros((4000,n),np.float32); H[np.arange(4000)[:,None],F]=1; f=P.astype(np.float32)@H.T; line=np.quantile(f,.99,axis=1); hit=f>=line[:,None]
    t=np.argsort(-o['own'])[:5]; od=np.argsort(-o['x']); m=(~mk[:,t]).sum(1); no1=H[:,t[0]]==0; stud=H[:,od[1:5]].sum(1); w=rk==1; out=[]
    for g,k in ((~mk[:,t[0]],no1),(m>=2,H[:,t].sum(1)<=1),(m>=3,H[:,t].sum(1)<=1)): out.append([g.mean(),line[g].mean()-line.mean(),hit[:,k].mean(),hit[g][:,k].mean(),k.mean()])
    g=~mk[:,od[0]]; z=no1; out.append([hit[:,z&(stud>=2)].mean(),hit[~mk[:,t[0]]][:,z&(stud>=2)].mean(),hit[:,z&(stud==0)].mean(),hit[~mk[:,t[0]]][:,z&(stud==0)].mean(),0])
    return out,w[:,od[0]].mean(),[P[:,od[j]][g&mk[:,od[j]]].mean()-P[:,od[j]][mk[:,od[j]]].mean() for j in range(1,5)],[w[g][:,od[1:5]].mean(0).mean()/w[:,od[1:5]].mean(0).mean(),w[g][:,od[50:]].mean()/w[:,od[50:]].mean()]
if __name__=='__main__':
    O=S.load(); S.proj(O)
    with Pool(4) as q: X=q.map(one,[(o,i) for i,o in enumerate(O)],chunksize=4)
    A=np.nanmean([x[0] for x in X],0)
    for n,r in zip(('most popular golfer misses','2+ of five most popular miss','3+ miss'),A): print(f'{n:30} happens {r[0]:.0%} | top 1% line moves {r[1]:+.1f} pts | lineups without him / with at most one of the five ({r[4]:.0%} of field): top 1% chance {r[2]:.2%} -> {r[3]:.2%}')
    r=A[3]; print(f'without the most popular golfer: with 2+ other studs (Data Golf 2-5) {r[0]:.2%} -> {r[1]:.2%} when he misses; with none {r[2]:.2%} -> {r[3]:.2%}')
    w=np.array([x[1] for x in X]); d=np.array([x[2] for x in X]).mean(1); q=np.array([x[3] for x in X]); k=w>=np.quantile(w,.9); print(f'weeks with the most dominant favorite (wins {w[k].mean():.0%}): others in the top five gain {d[k].mean():+.1f} pts when he misses, win chance x{q[k,0].mean():.2f}; rank 51+ x{q[k,1].mean():.2f}')
