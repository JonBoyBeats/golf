"""How far down the list is still good? And does low ownership help among good lineups?"""
import pickle,numpy as np
X=pickle.load(open('/tmp/claude-0/s/081726653978/scratchpad/banks.pkl','rb')); rk=lambda v:np.argsort(np.argsort(v))/len(v); rng=np.random.default_rng(0)
BIN=[(0,10),(10,50),(50,200),(200,500),(500,2000),(2000,5000),(5000,10000),(10000,30000)]; KEEP=(50,200,500,1000,2000,3000,5000,10000,30000)
H={'try':[x for x in X if x['i']%2==0],'confirm':[x for x in X if x['i']%2==1],'both':X}
R={'projection':lambda x:x['proj'],'chance of 6/6':lambda x:x['c6'],'projection + 6/6':lambda x:rk(x['proj'])+rk(x['c6'])}
ci=lambda d,f=100:(lambda b:f'{f*np.nanmean(d):+.2f} [{f*np.percentile(b,5):+.2f}, {f*np.percentile(b,95):+.2f}]')(np.nanmean(d[rng.integers(0,len(d),(3000,len(d)))],1))
for n,f in R.items():
    print('\nranked by',n)
    for h in ('try','confirm'):
        o=[np.argsort(-f(x)) for x in H[h]]
        print(f'  {h:8} slice  '+''.join(f'{f"{a+1}-{b}":>14}' for a,b in BIN)); print('   top 10%/1%  '+''.join(f'{np.mean([(x["fin"][q[a:b]]<=.1).mean() for x,q in zip(H[h],o)]):7.1%}{np.mean([(x["fin"][q[a:b]]<=.01).mean() for x,q in zip(H[h],o)]):7.2%}' for a,b in BIN))
        print('   keep        '+''.join(f'{k:>14,}' for k in KEEP)); print('   top 10%/1%  '+''.join(f'{np.mean([(x["fin"][q[:k]]<=.1).mean() for x,q in zip(H[h],o)]):7.1%}{np.mean([(x["fin"][q[:k]]<=.01).mean() for x,q in zip(H[h],o)]):7.2%}' for k in KEEP)); print('   own, golfers'+''.join(f'{np.mean([x["own"][q[:k]].mean() for x,q in zip(H[h],o)]):8.0f}{np.mean([len(np.unique(x["L"][q[:k]])) for x,q in zip(H[h],o)]):6.0f}' for k in KEEP))
print('\nLOW OWNERSHIP among the best by projection: lowest-owned third minus highest-owned third, at the same projection (compared inside 10 projection steps)')
for K in (200,500,2000,5000,30000):
    for h in ('try','confirm','both'):
        d=[]
        for x in H[h]:
            q=np.argsort(-x['proj'])[:K]; z=[]
            for b in np.array_split(q,10): w=b[np.argsort(x['own'][b],kind='stable')]; m=len(w)//3; z.append([(x['fin'][w[:m]]<=c).mean()-(x['fin'][w[-m:]]<=c).mean() for c in (.01,.1)]+[x['own'][w[:m]].mean(),x['own'][w[-m:]].mean()])
            d.append(np.mean(z,0))
        d=np.array(d); print(f'  top {K:6,} {h:8} top 1% {ci(d[:,0]):26} top 10% {ci(d[:,1]):26} ownership {d[:,2].mean():.0f} vs {d[:,3].mean():.0f}')
