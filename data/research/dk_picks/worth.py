"""What are better projections, or better player calls, worth to the locked process? 2020 to 2024. The bank stays fixed; only the ranking and the picks change."""
import sys,pickle; sys.path[:0]=['/home/user/golf/data/research/dk_cut','/home/user/golf/data/research/dk_fill']
import cut as C,fill as W,numpy as np
from multiprocessing import Pool
PLAN=('3+ different, 50% max',30,200,500); M=6
def calls(o,rng,skill,k=5,fade=3):                         # made-up calls with a known true edge: `skill` = how much our hunch knows about what will happen
    pts,pr,own=o['pts'],o['proj'],o['own']; r=pts-pr; s=skill*r/r.std()+rng.normal(0,1,len(r)); pool=np.argsort(-own)[:45]; core=pool[np.argsort(-s[pool])[:k]]; pop=np.argsort(-own)[:15]; pop=np.array([j for j in pop if j not in core]); fd=pop[np.argsort(s[pop])[:fade]]; return core,fd,r[pool].mean(),r[np.argsort(-own)[:15]].mean()
def res(x,o,L,pr,c6,bonus,rng,ban=None):
    v=W.rk(pr[L].sum(1))+W.rk(c6)+0
    if bonus is not None: v=W.rk((pr+bonus)[L].sum(1))+W.rk(c6)
    if ban is not None and len(ban): v=np.where(np.isin(L,ban).any(1),-9,v)
    od=np.argsort(-v)[:5000]; ten=x['fin'][np.array(W.TEN[PLAN[0]](L,od,None))]; p=np.mean([W.plan(x,od,np.random.default_rng((x['i'],9,s)),*PLAN) for s in range(4)],0); return [(ten<=.1).mean(),(ten<=.1).any(),p[1],p[2]]
def one(a):
    x,o=a; L=x['L'].astype(int); pr=o['proj']; c6=x['c6']; i=x['i']; n=len(pr); out={}; w=np.sqrt(o['own']); cor=lambda v:np.corrcoef(v*1.,o['pts'])[0,1]; out['as locked']=[*res(x,o,L,pr,c6,None,None),0,0,cor(pr)]
    for lam in (.03,.06,.10):                              # sharper projections: a little real extra information plus matching noise
        z=[]
        for s in range(3): rng=np.random.default_rng((i,1,s)); r=o['pts']-pr; e=lam*r+rng.normal(0,np.sqrt(lam*(1-lam))*r.std(),n); z.append([*res(x,o,L,pr+e,c6,None,None),0,0,cor(pr+e)])
        out[f'projections sharper {lam}']=np.mean(z,0)
    for sk in (0.,.1,.2,.35):
        for mode in ('core+fade','core','fade'):
            z=[]
            for s in range(3):
                rng=np.random.default_rng((i,2,s)); co,fd,m1,m2=calls(o,rng,sk); r=o['pts']-pr; b=np.zeros(n); b[co]=M; z.append([*res(x,o,L,pr,c6,b if 'core' in mode else None,None,fd if 'fade' in mode else None),r[co].mean()-m1,r[fd].mean()-m2,0])
            out[f'{mode} skill {sk}']=np.mean(z,0)
    gap=np.zeros(n); own=x and o['own']; q=np.c_[np.ones(n),o['sal']/1000,np.log(np.clip(own,5e-4,None))]; gap=o['x0']-q@np.linalg.lstsq(q*w[:,None],o['x0']*w,rcond=None)[0]; r=o['pts']-pr; J=o['raw']; pool=np.argsort(-own)[:45]; pop=np.argsort(-own)[:15]
    lowj=np.nanpercentile(J,20); hij=np.nanpercentile(J,80)
    rules={'core = biggest Data Golf gaps':(pool[np.argsort(-gap[pool])[:5]],[]),'core = gaps, JBB not low':([j for j in pool[np.argsort(-gap[pool])] if not J[j]<=lowj][:5],[]),'fade = popular with JBB in bottom fifth':([],[j for j in pop if J[j]<=lowj][:3]),'fade = popular, biggest Data Golf minus':([],pop[np.argsort(gap[pop])[:3]]),'fade = popular, both agree':([],[j for j in pop if J[j]<=lowj and gap[j]<0][:3])}
    for k,(co,fd) in rules.items(): co,fd=np.array(co,int),np.array(fd,int); b=np.zeros(n); b[co]=M; out[k]=[*res(x,o,L,pr,c6,b if len(co) else None,None,fd),r[co].mean()-r[pool].mean() if len(co) else np.nan,r[fd].mean()-r[pop].mean() if len(fd) else np.nan,0]
    k=o['own']>.005; f=lambda v:np.corrcoef(v[k]*1.,o['pts'][k])[0,1]; out['_fit']=[f(o['sal']),f(o['x0']),f(pr),0,0,0,0]
    return out
if __name__=='__main__':
    X=pickle.load(open('/tmp/claude-0/s/081726653978/scratchpad/banks.pkl','rb')); O=C.B.slates()
    with Pool(4) as q: Z=q.map(one,[(x,O[x['i']]) for x in X],chunksize=3)
    K=[k for k in Z[0] if k!='_fit']; u=np.array([z['_fit'] for z in Z]).mean(0); print('how well each lines up with real points: salary alone %.3f, Data Golf alone %.3f, locked blend (Data Golf + salary + ownership) %.3f'%tuple(u[:3])); A=np.array([[z[k] for k in K] for z in Z],float); rng=np.random.default_rng(0); I=rng.integers(0,len(A),(3000,len(A))); ci=lambda d:f'{100*d.mean():+.1f} [{100*np.percentile(d[I].mean(1),5):+.1f}, {100*np.percentile(d[I].mean(1),95):+.1f}]'
    print(len(A),'slates\n'+f'{"":42}ten top 10%  weeks live  money top 10% / top 1% | money top 10% minus locked | edge vs random picks, points: core / fades | projection fit')
    for j,k in enumerate(K): a=np.nanmean(A[:,j],0); print(f'{k:42}{a[0]:9.1%}{a[1]:11.0%}{a[2]:11.1%} /{a[3]:6.2%}     | {ci(A[:,j,2]-A[:,0,2]):22} | {a[4]:+5.1f} / {a[5]:+5.1f} | {a[6]:.3f}')
