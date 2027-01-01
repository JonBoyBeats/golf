"""Ways to choose the ten everywhere lineups, and whole-week plans. Ranked by projection and 6/6 chance, averaged."""
import sys,pickle; sys.path.insert(0,'/home/user/golf/data/research/dk_sim')
import numpy as np,portfolio as PF
from multiprocessing import Pool
rk=lambda v:np.argsort(np.argsort(v))/len(v)
def take(L,od,k,share=5,cap=1.,start=()):                  # walk down the list; share = most golfers in common with any lineup already taken; cap = most of the k any golfer may be in
    out=[]; M=[set(L[j]) for j in start]; use={}; mx=max(1,int(round(cap*k)))
    for j in od:
        s=set(L[j])
        if any(len(s&m)>share for m in M) or any(use.get(g,0)>=mx for g in s): continue
        out.append(j); M.append(s)
        for g in s: use[g]=use.get(g,0)+1
        if len(out)==k: break
    return out
TEN={'ten best':lambda L,od,r:take(L,od,10),'ten best, 2+ different':lambda L,od,r:take(L,od,10,4),'ten best, 3+ different':lambda L,od,r:take(L,od,10,3),'ten best, 70% max':lambda L,od,r:take(L,od,10,5,.7),'ten best, 50% max':lambda L,od,r:take(L,od,10,5,.5),'ten best, 30% max':lambda L,od,r:take(L,od,10,5,.3),'3+ different, 50% max':lambda L,od,r:take(L,od,10,3,.5),
 'random from top 50':lambda L,od,r:list(r.choice(od[:50],10,False)),'random from top 200':lambda L,od,r:list(r.choice(od[:200],10,False)),'random from top 500':lambda L,od,r:list(r.choice(od[:500],10,False)),'random from top 2,000':lambda L,od,r:list(r.choice(od[:2000],10,False))}
pay=lambda f:PF.PAY[np.minimum((f*10000).astype(int),9999)]
ENT=dict(flag=(10,15.),mid=(60,3.),big=(150,.5))
def plan(x,od,r,ten,nB,dB,dC):                             # nB different lineups fill the 20-max seats left after the ten; the 150 takes them all, then samples from the top dC
    L=x['L']; A=TEN[ten](L,od,r); rest=[j for j in r.permutation(od[:dB]) if j not in A]; B=take(L,rest,nB,4,1.,A) if nB else []; used=set(A)|set(B); C=[j for j in r.permutation(od[:dC]) if j not in used][:150-len(A)-len(B)]
    w={}
    for j in A: w[j]=15+3*3+.5
    seat=30*3/nB if nB else 0
    for j in B: w[j]=seat+.5
    for j in C: w[j]=.5
    j=np.array(list(w)); v=np.array([w[k] for k in j]); f=x['fin'][j]; return v.sum(),(v*(f<=.1)).sum()/v.sum(),(v*(f<=.01)).sum()/v.sum(),(v*pay(f)).sum()/v.sum()-1,(f<=.01).any(),len(np.unique(L[j])),(v*(f<=.2)).sum()/v.sum()
PLANS={'Jon: 10 / 30 from top 200 / 110 from top 500':('3+ different, 50% max',30,200,500),'same, ten best straight':('ten best',30,200,500),'same, ten random from top 50':('random from top 50',30,200,500),'30 from top 50, 110 from top 200':('3+ different, 50% max',30,50,200),'30 from top 500, 110 from top 2,000':('3+ different, 50% max',30,500,2000),'only 10 more in the 20-maxes':('3+ different, 50% max',10,200,500),'20 more in the 20-maxes':('3+ different, 50% max',20,200,500)}
def one(x):
    od=np.argsort(-(rk(x['proj'])+rk(x['c6'])))[:5000]; L=x['L']; T=[];P=[]
    for n,f in TEN.items():
        z=[]
        for s in range(12 if 'random' in n else 1): j=np.array(f(L,od,np.random.default_rng((x['i'],s)))); q=x['fin'][j]; c=np.bincount(L[j].ravel()); z.append([(q<=.1).mean(),(q<=.01).mean(),(q<=.1).any(),(q<=.01).any(),(c>0).sum(),c.max()/len(j),(q>.5).all(),len(j)])
        T.append(np.mean(z,0))
    for a in PLANS.values(): P.append(np.mean([plan(x,od,np.random.default_rng((x['i'],9,s)),*a) for s in range(8)],0))
    return np.array(T),np.array(P)
if __name__=='__main__':
    X=pickle.load(open('/tmp/claude-0/s/081726653978/scratchpad/banks.pkl','rb')); rng=np.random.default_rng(0)
    with Pool(4) as q: Z=q.map(one,X,chunksize=4)
    T=np.array([z[0] for z in Z]); P=np.array([z[1] for z in Z]); i=np.array([x['i'] for x in X]); ci=lambda d:(lambda b:f'{100*d.mean():+.1f} [{100*np.percentile(b,5):+.1f}, {100*np.percentile(b,95):+.1f}]')(d[rng.integers(0,len(d),(3000,len(d)))].mean(1))
    for h,m in (('try',i%2==0),('confirm',i%2==1)):
        t=T[m].mean(0); print(f'\nTHE TEN, {h} ({m.sum()} slates)   lineups top 10%, top 1% | weeks with a top 10%, a top 1% | all ten in bottom half | golfers, most used')
        for n,a in zip(TEN,t): print(f'  {n:26}{a[0]:7.1%}{a[1]:7.2%} |{a[2]:5.0%}{a[3]:5.0%} |{a[6]:5.0%} |{a[4]:5.0f}{a[5]:6.0%}{"" if a[7]>9.9 else "  short "+format(a[7],".1f")}')
        p=P[m].mean(0); print(f'WHOLE WEEK, {h}   money in top 20%, top 10%, top 1% | weeks with a top 1% | golfers | return (noisy) | weeks up, weeks losing 75%+')
        for k,n in enumerate(PLANS): a=p[k]; print(f'  {n:46}{a[6]:6.1%}{a[1]:7.1%}{a[2]:7.2%} |{a[4]:5.0%} |{a[5]:4.0f} |{a[3]:+6.0%} |{(P[m][:,k,3]>0).mean():5.0%}{(P[m][:,k,3]<-.75).mean():5.0%}')
    print('\nboth halves, minus "ten best": top 10% rate | weeks with a top 10% | weeks with a top 1%'); [print(f'  {n:26}{ci(T[:,k,0]-T[:,0,0]):24}| {ci(T[:,k,2]-T[:,0,2]):24}| {ci(T[:,k,3]-T[:,0,3])}') for k,n in enumerate(TEN) if k]
    print('\nboth halves, minus Jon plan: money in top 10% | top 1% | spread of weekly return'); [print(f'  {n:46}{ci(P[:,k,1]-P[:,0,1]):24}| {ci(P[:,k,2]-P[:,0,2]):22}| money in top 10% swings {100*P[:,k,1].std():.0f} vs {100*P[:,0,1].std():.0f}') for k,n in enumerate(PLANS) if k]; print('weekly cost',P[0,0,0].round(2),'| return all weeks, Jon plan',ci(P[:,0,3]))
