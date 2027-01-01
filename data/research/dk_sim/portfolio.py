"""20 lineups a slate, graded on what really happened. Same projections for every method.
Which lineups: by projection, or by the simulation's chance of a top 1% or its payout against a simulated field. How concentrated: a cap on any golfer's share.
The sim sees ownership with an error about the size of a good paid projection; the real field is graded with real ownership."""
import sim as S,numpy as np,sys
from multiprocessing import Pool
CAPS=[1.,.8,.6,.5,.4,.3,.2]; RULE=['projection','sim top 1%','sim payout','half projection half sim','chance of 6/6 cuts','half projection half 6/6','popular-miss scenarios']; NL=20; NF=8000; NS=700
def curve(M=10000):                                        # made-up top-heavy contest: $1 entry, 15% rake, 10% of the pool to first, about 22% paid
    r=np.arange(1,M+1.); p=np.where(r<=.22*M,r**-.78,0); p=p/p.sum()*.85*M; p=np.where(r<=.22*M,np.maximum(p,1.6),0); p[0]=.1*.85*M; f=(.85*M-p[0]-1.6*(p==1.6).sum())/p[1:][p[1:]>1.6].sum(); p[1:]=np.where(p[1:]>1.6,np.maximum(1.6,p[1:]*f),p[1:]); return p*(.85*M/p.sum())
PAY=curve(); CUM=np.r_[0,np.cumsum(PAY)]
def pay(above,ties): a=np.minimum((above/NF*10000).astype(int),9999); b=np.minimum(a+np.maximum(1,ties/NF*10000).astype(int),10000); return (CUM[b]-CUM[a])/(b-a)
def pick(H,val,cap):                                       # best first, nobody over the cap, no two lineups the same
    alive=np.ones(len(H),bool); use=np.zeros(H.shape[1]); mx=max(1,round(cap*NL)); out=[]; v=val.copy()
    while len(out)<NL and alive.any():
        i=np.argmax(np.where(alive,v,-1e9)); out.append(i); alive[i]=False; use+=H[i]; full=use>=mx
        if full.any(): alive&=H[:,full].sum(1)==0
    return out
def scen(H,p,cap,pc,own,rng):                              # lineup by lineup: some of the ten most popular miss the cut (Data Golf's odds), take the best projection without them
    top=np.argsort(-own)[:10]; alive=np.ones(len(H),bool); use=np.zeros(H.shape[1]); mx=max(1,round(cap*NL)); out=[]
    for _ in range(200):
        bad=top[rng.random(10)>pc[top]]; ok=alive&(H[:,bad].sum(1)==0)
        if not ok.any(): continue
        i=np.argmax(np.where(ok,p,-1e9)); out.append(i); alive[i]=False; use+=H[i]; full=use>=mx
        if full.any(): alive&=H[:,full].sum(1)==0
        if len(out)==NL or not alive.any(): break
    return out
def inc(L,n): h=np.zeros((len(L),n),np.float32); h[np.arange(len(L))[:,None],L]=1; return h
def tilt(pr,sal,d):                                        # favour projection, with a salary slope set so lineups spend about $49,400
    lo,hi=-.02,.03
    for _ in range(30):
        m=(lo+hi)/2; v=pr-m*(sal-7500); w=np.exp((v-v.max())/d)
        if (w*sal).sum()/w.sum()>8230: lo=m
        else: hi=m
    return w
def one(a):
    o,seed=a; rng=np.random.default_rng(seed); n=len(o['x']); sal,own,pr=o['sal'],o['own'],o['proj']; guess=own*np.exp(rng.normal(0,.3,n)); guess*=6/guess.sum()
    W=lambda d:S.draw(tilt(pr,sal,d),sal,12000,rng,48500); C=np.unique(np.sort(np.r_[W(5.5),W(11.)],1),axis=0); p=pr[C].sum(1); j=np.argsort(-p); C=C[np.r_[j[:3000],rng.choice(j[3000:],min(3000,len(j)-3000),replace=False)]]; p=pr[C].sum(1)
    F=S.field(guess,sal,3000,rng); P,_,_=S.points(o,NS,rng); P=P.astype(np.float32); H=inc(C,n); cs=P@H.T; fs=np.sort(P@inc(F,n).T,1)
    t1=np.zeros(len(C)); roi=t1.copy()
    for s in range(len(P)): ab=3000-np.searchsorted(fs[s],cs[s],'right'); t1+=ab<30; roi+=pay(ab*NF/3000,np.ones(len(C)))
    t1/=len(P); roi/=len(P); z=lambda v:(v-v.mean())/v.std(); c6=np.log(np.clip(o['pc'],.02,1))[C].sum(1); V=[p,t1,roi,z(p)+z(roi),c6,z(p)+z(c6),None]
    R=np.sort(o['pts'][S.field(own,sal,NF,rng)].sum(1)); out=np.zeros((len(RULE),len(CAPS),11))
    for a,val in enumerate(V):
        for b,c in enumerate(CAPS):
            i=pick(H,val,c) if val is not None else scen(H,p,c,o['pc'],guess,rng); l=C[i]; s=o['pts'][l].sum(1); ab=NF-np.searchsorted(R,s,'right'); tie=np.searchsorted(R,s,'right')-np.searchsorted(R,s,'left'); q=ab/NF; m=pay(ab,tie)
            out[a,b]=[m.mean()-1,(q<.01).mean(),(q<.1).mean(),(q<.2).mean(),q.mean(),len(np.unique(l)),s.mean(),own[l].sum(1).mean()*100,len(i),np.bincount(l.ravel()).max()/len(i),(o['cut'][l].sum(1)==6).mean()]
    return out,(~o['cut'][np.argsort(-own)[:5]]).sum(),len(np.unique(F)),roi[pick(H,roi,.5)].mean()-1
if __name__=='__main__':
    O=S.load(); S.proj(O); part,of=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (0,1)
    with Pool(4) as q: X=q.map(one,[(o,100+i) for i,o in enumerate(O) if i%of==part],chunksize=2)
    A=np.array([x[0] for x in X]); Y=np.array([x[1] for x in X]); rng=np.random.default_rng(1); I=rng.integers(0,len(A),(2000,len(A)))
    print(len(A),'slates, 20 lineups each; $1 made-up top-heavy contest paying out 85%\n'); print(f'{"rank by":26}{"cap":>5}{"golfers":>9}{"made":>6}{"most used":>11}{"lineup pts":>11}{"own":>6}{"6/6":>6}{"avg finish":>11}{"top 20%":>9}{"top 10%":>9}{"top 1%":>8}   return [90%]          losing weeks')
    for a,r in enumerate(RULE):
        for b,c in enumerate(CAPS):
            m=A[:,a,b].mean(0); bb=A[I,a,b,0].mean(1); print(f'{r:26}{c:5.0%}{m[5]:9.1f}{m[8]:6.1f}{m[9]:11.0%}{m[6]:11.1f}{m[7]:6.0f}{m[10]:6.1%}{100*m[4]:11.1f}{100*m[3]:9.1f}{100*m[2]:9.1f}{100*m[1]:8.2f}   {m[0]:+.0%} [{np.percentile(bb,5):+.0%}, {np.percentile(bb,95):+.0%}]   {(A[:,a,b,0]<0).mean():.0%}')
    print('\nSame slates, sim minus projection (cap 50%), 90% ranges: '); 
    for a in range(1,len(RULE)):
        for k,l in ((1,'top 1%'),(2,'top 10%'),(10,'6/6 through the cut'),(4,'avg finish (minus = better)')): d=100*(A[:,a,3,k]-A[:,0,3,k]); e=d[I].mean(1); print(f'  {RULE[a]:26}{l:30}{d.mean():+.2f} [{np.percentile(e,5):+.2f}, {np.percentile(e,95):+.2f}]  better on {(d>0).mean() if k!=4 else (d<0).mean():.0%}, same on {(d==0).mean():.0%}')
    print('\nCaps, averaged over the ways to rank: 80% cap minus 30% cap'); 
    for k,l in ((1,'top 1%'),(2,'top 10%'),(3,'top 20%'),(4,'avg finish')): d=100*(A[:,:,1,k]-A[:,:,5,k]).mean(1); e=d[I].mean(1); print(f'  {l:12}{d.mean():+.2f} [{np.percentile(e,5):+.2f}, {np.percentile(e,95):+.2f}]')
    print('weekly swing in return (spread between weeks), by cap:',{f'{c:.0%}':round(float(A[:,:,b,0].mean(1).std()),1) for b,c in enumerate(CAPS)}); print('sim expected its own picks (cap 50%) to return',f'{np.mean([x[3] for x in X]):+.0%}, they returned {A[:,2,3,0].mean():+.0%}')

    print('\nweeks when none or one of the five most popular missed, then weeks when two or more did (cap 50%): top 1%, top 10%, 6/6')
    for a,r in enumerate(RULE): print(f'  {r:26}',' | '.join(' '.join(f'{100*A[g,a,3,k].mean():6.1f}' for k in (1,2,10)) for g in (Y<2,Y>=2)))
    print('share of weeks with at least one top 1% lineup, by cap:'); 
    for a,r in enumerate(RULE): print(f'  {r:26}',' '.join(f'{(A[:,a,b,1]>0).mean():6.0%}' for b in range(len(CAPS))))
    print('spread of weekly top 10% share, by cap:',' '.join(f'{100*A[:,:,b,2].std(0).mean():.1f}' for b in range(len(CAPS))))
