"""Version 1 of our score, 2020-2024 only. Four pieces on top of Data Golf: tee to green form, field-adjusted 3+ rounds, short putting, time off.
Each year is scored with weights learned on the OTHER four years. Compares one set of weights for everyone with separate weights by tier. Missing pieces count as average."""
import io,contextlib,importlib.util,numpy as np
from pathlib import Path
P=Path(__file__).resolve().parents[1]
def load(n,f):
    s=importlib.util.spec_from_file_location(n,P/f/'analyze.py'); m=importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
M=load('r6','round6_sharpen'); R4=load('r4','round4_blowups'); R5=load('r5','round5_course_match'); R3=load('r3b','round3_upside'); R,d,n=M.R,M.d,M.n
assert (d['id']==R4.d['id']).all() and (d['id']==R5.d['id']).all()
def zs(v):
    o=np.full(n,np.nan)
    for i in R.idx:
        k=i[~np.isnan(v[i])]
        if len(k)>=20 and v[k].std()>0: o[k]=(v[k]-v[k].mean())/v[k].std()
    return o
off=d['off']; rest=np.where(off<1.5,1.,np.where((off>=2.5)&(off<8.5),-1.,0.)); short=zs(M.Z[:,7]+M.Z[:,8])
NM=['Tee to green form','3+ rounds (field adj.)','Short putting','Time off']; S=np.nan_to_num(np.c_[M.Z[:,0],M.Z[:,3],short,rest]); have=(~np.isnan(np.c_[M.Z[:,0],M.Z[:,3],short])).sum(1)
x=R.x; y=d['sg']; yr=d['yr']; E=d['ev'].astype(int); hc=d['hascut']==1; tier=np.where(d['pct']>=.75,0,np.where(d['pct']>=.25,1,2)); TN=['top quarter','middle half','bottom quarter']; rng=np.random.default_rng(4)
def dem(v,m):
    o=v.astype(float).copy()
    for i in R.idx:
        k=i[m[i]]
        if len(k): o[k]=v[k]-v[k].mean(0)
    return o
def fit(m,ridge=0.):                                       # strokes per step, Data Golf's rating held fixed
    X=dem(np.c_[x,S],m)[m]; t=dem(y,m)[m]; return np.linalg.solve(X.T@X+ridge*np.diag([0]+[1]*S.shape[1]),X.T@t)[1:]
def score(kind,tr):
    if kind=='equal': u=S.sum(1); X=dem(np.c_[x,u],tr)[tr]; b=np.linalg.lstsq(X,dem(y,tr)[tr],rcond=None)[0][1]; return b*u
    w=fit(tr)
    if kind=='one set': return S@w
    o=np.zeros(n)
    for t in range(3): wt=fit(tr&(tier==t)); o[tier==t]=S[tier==t]@(wt if kind=='by tier' else (wt+w)/2)
    return o
KS=['equal','one set','by tier','half and half']; A={k:np.zeros(n) for k in KS}
for q in range(2020,2025):
    for k in KS: m=yr==q; A[k][m]=score(k,yr!=q)[m]
for k in KS: A[k]=dem(A[k],np.ones(n,bool))
rk=lambda a:np.argsort(np.argsort(a)); cor=lambda a,b:np.corrcoef(rk(a),rk(b))[0,1]
def bs(T,f,B=800): T=np.array(T,float); return f(T),*np.percentile([f(T[rng.integers(0,len(T),len(T))]) for _ in range(B)],[5,95])
def close(a,m=None,gap=.15,mn=.08):                        # near-even pairs where our score leans one way
    W=[]
    for i in R.idx:
        k=i if m is None else i[m[i]]
        p,q=np.triu_indices(len(k),1); p,q=k[p],k[q]; da=a[p]-a[q]; g=(abs(x[p]-x[q])<gap)&(abs(da)>=mn); r=(y[p]-y[q])[g]*np.sign(da[g]); W.append(((r>0).sum()+.5*(r==0).sum(),g.sum(),yr[i[0]]))
    W=np.array(W,float); f=lambda T:100*T[:,0].sum()/max(T[:,1].sum(),1); return bs(W,f),[f(W[W[:,2]==q]) for q in range(2020,2025)],int(W[:,1].sum())
def slope(a,m=None):                                       # strokes that really showed up per stroke our score promised
    W=[]
    for i in R.idx:
        k=i if m is None else i[m[i]]
        if len(k)<8: continue
        u=a[k]-a[k].mean(); t=(y-x)[k]; W.append((u@(t-t.mean()),u@u,yr[i[0]]))
    W=np.array(W); f=lambda T:T[:,0].sum()/T[:,1].sum(); return bs(W,f),[f(W[W[:,2]==q]) for q in range(2020,2025)]
if __name__=='__main__':
    print('weights on all five years, strokes a round per step'); w=fit(np.ones(n,bool)); print('  everyone       ',{a:round(float(b),3) for a,b in zip(NM,w)})
    for t in range(3): print(f'  {TN[t]:15}',{a:round(float(b),3) for a,b in zip(NM,fit(tier==t))})
    print('  one set, leaving out each year',[np.round(fit(yr!=q),3).tolist() for q in range(2020,2025)]); print('pieces available per golfer (form counts 2, putting 1):',{int(k):int(v) for k,v in zip(*np.unique(have,return_counts=True))})
    print('\nOUT OF SAMPLE BY YEAR')
    for k in KS:
        a=A[k]; C=bs([cor(x[i]+a[i],y[i])-cor(x[i],y[i]) for i in R.idx],np.mean); (c,yc,N)=close(a); (b,yb)=slope(a)
        print(f'{k:14} size {a.std():.3f} | rank corr gain {C[0]:+.4f} [{C[1]:+.4f}, {C[2]:+.4f}] | delivered per stroke promised {b[0]:+.2f} [{b[1]:+.2f}, {b[2]:+.2f}] {np.round(yb,2).tolist()} | close calls {c[0]:.1f}% [{c[1]:.1f}, {c[2]:.1f}] n {N} {np.round(yc,1).tolist()}')
    print('  Data Golf alone, rank corr',round(np.mean([cor(x[i],y[i]) for i in R.idx]),3)); a=A['one set']
    print('\nWHERE DOES IT WORK? one set of weights')
    rank=np.zeros(n)
    for i in R.idx: rank[i]=len(i)-rk(x[i])
    big=np.zeros(n,bool)
    for i in R.idx: big[i]=len(i)>=100
    for l,m in [(TN[t],tier==t) for t in range(3)]+[(f'ranked {p}-{q}, 100+ fields',big&(rank>=p)&(rank<=q)) for p,q in ((1,15),(16,30),(31,50),(51,80),(81,200))]:
        b,yb=slope(a,m); c,yc,N=close(a,m); print(f'  {l:28} delivered {b[0]:+.2f} [{b[1]:+.2f}, {b[2]:+.2f}] {np.round(yb,1).tolist()} | close calls {c[0]:.1f}% [{c[1]:.1f}, {c[2]:.1f}] n {N}')
    print('\nWHAT IT LOOKS LIKE: our most and least liked fifth each week, against Data Golf')
    ds=dem(y-x,np.ones(n,bool))
    for l,lo,hi in (('most liked fifth',.8,1.01),('second',.6,.8),('middle',.4,.6),('fourth',.2,.4),('least liked fifth',-1,.2)):
        m=np.zeros(n,bool)
        for i in R.idx: p=rk(a[i])/(len(i)-1); m[i]=(p>=lo)&(p<hi)
        g=lambda v,mm,k:bs([(v[i][mm[i]].sum(),mm[i].sum()) for i in R.idx],lambda T:k*T[:,0].sum()/T[:,1].sum()); r=g(ds,m,1); t=g(d['t20']-d['p20']-(d['t20']-d['p20']).mean(),m,100); c=g(d['cut']-d['pc']-(d['cut']-d['pc'])[hc].mean(),m&hc,100)
        print(f'  {l:18} strokes {r[0]:+.2f} [{r[1]:+.2f}, {r[2]:+.2f}]  top 20: said {100*d["p20"][m].mean():.1f}%, extra {t[0]:+.1f} [{t[1]:+.1f}, {t[2]:+.1f}]  made cut extra {c[0]:+.1f} [{c[1]:+.1f}, {c[2]:+.1f}]  by year '+' '.join(f'{100*((d["t20"]-d["p20"])[m&(yr==q)]).mean():+.1f}' for q in range(2020,2025)))
    print('\nTAGS: top fifth of the week unless noted; extra beyond Data Golf')
    def top(v,f=.8):
        m=np.zeros(n,bool)
        for i in R.idx:
            k=i[~np.isnan(v[i])]
            if len(k)>=20: m[k]=v[k]>=np.quantile(v[k],f)
        return m
    T={'Bomber':top(R3.Z[:,5]),'Volatile (most doubles)':top(-R4.Z[:,0]),'Bomber and volatile':top(R3.Z[:,5])&top(-R4.Z[:,0]),'Course history, middle half':top(R5.Z[:,4])&(tier==1),'Played last week, outside top quarter':(off<1.5)&(tier>0),'Liked by score + any upside tag':None}
    lk=top(a); T['Liked by score + any upside tag']=lk&(T['Bomber']|T['Volatile (most doubles)']|T['Course history, middle half'])
    r20=d['t20']-d['p20']; r20=r20-r20.mean(); r10=d['t10']-d['p10']; r10=r10-r10.mean(); rc=d['cut']-d['pc']; rc=rc-rc[hc].mean()
    for l,m in T.items():
        g=lambda v,mm:'%+.1f [%+.1f, %+.1f]'%bs([(v[i][mm[i]].sum(),mm[i].sum()) for i in R.idx],lambda T:100*T[:,0].sum()/max(T[:,1].sum(),1)); print(f'  {l:38} {m.sum()/len(R.idx):4.0f} a week | top 20 said {100*d["p20"][m].mean():.1f}% extra {g(r20,m)} by year '+' '.join(f'{100*r20[m&(yr==q)].mean():+.1f}' for q in range(2020,2025))+f' | top 10 {g(r10,m)} | made cut {g(rc,m&hc)}')
