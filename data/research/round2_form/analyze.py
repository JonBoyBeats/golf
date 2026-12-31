"""Round 2: is form real or luck, and does it add to Data Golf? 2020-2024 only.
Agreed stats: approach and tee to green (last 12 vs last 50), putting (same, both directions), rounds gaining 3+ in the last 12. PGA Tour shot-tracked rounds."""
import sys,io,json,gzip,contextlib,numpy as np
from pathlib import Path
from datetime import date
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'round1_blind_spots')); import analyze as A
with contextlib.redirect_stdout(io.StringIO()): d=A.build()
rng=np.random.default_rng(5); K=['sg_app','sg_t2g','sg_putt','sg_total']; R={}; NX={}
for y in range(2017,2025):
    for e in json.load(gzip.open(A.H/f'rounds/pga_{y}.json.gz')).values():
        q=date.fromisoformat(e['event_completed']).toordinal()
        for s in e['scores']:
            for i in range(1,5):
                r=s.get(f'round_{i}')
                if r and all(r.get(k) is not None for k in K):
                    v=[r[k] for k in K]; R.setdefault(s['dg_id'],[]).append((q,i,*v))
                    if i<3: NX.setdefault((s['dg_id'],q),[]).append(v)
R={g:np.array(sorted(v)) for g,v in R.items()}
n=len(d['x']); F=np.full((n,4),np.nan); L12=np.full((n,3),np.nan); O38=L12.copy(); N=L12.copy()
for j in range(n):
    h=R.get(int(d['id'][j])); end=d['end'][j]
    if h is None: continue
    h=h[h[:,0]<end-3][-50:]
    if len(h)<50 or h[-12,0]<end-270: continue             # needs 50 tracked rounds, the last 12 inside nine months
    a=h[-12:]; F[j]=[*(a[:,2:5].mean(0)-h[:,2:5].mean(0)),(a[:,5]>=3).mean()]; L12[j]=a[:,2:5].mean(0); O38[j]=h[:-12,2:5].mean(0)
    w=NX.get((int(d['id'][j]),end))
    if w and len(w)==2: N[j]=np.mean(w,0)[:3]
ok=~np.isnan(F[:,0]); E=d['ev'].astype(int); idx=[np.where((E==i)&ok)[0] for i in range(E.max()+1)]; idx=[i for i in idx if len(i)>=20]
x=d['x'].copy()
for h in (0,1): m=d['hascut']==h; x[m]*=(x[m]@d['sg'][m])/(x[m]@x[m])
print(f'golfer-events with enough tracked rounds: {ok.sum()} of {n}, events {len(idx)}')
names=['Approach, 12 vs 50','Tee to green, 12 vs 50','Putting, 12 vs 50','3+ rounds in last 12']; Z=np.full((n,4),np.nan)
for i in idx: Z[i]=(F[i]-F[i].mean(0))/F[i].std(0)
def fit(cols,y,mask=None):                                 # holds Data Golf's rating fixed; events are the unit
    XX=[];XY=[]; keep=[]
    for i in idx:
        i=i if mask is None else i[mask[i]]
        if len(i)<8: continue
        X=np.c_[x[i],Z[i][:,cols]]; X=X-X.mean(0); t=y[i]-y[i].mean(); XX.append(X.T@X); XY.append(X.T@t); keep.append(d['yr'][i[0]])
    XX,XY,keep=np.array(XX),np.array(XY),np.array(keep); sol=lambda w:np.linalg.solve(np.einsum('i,ijk',w,XX),w@XY)
    B=np.array([sol(np.bincount(rng.integers(0,len(XX),len(XX)),minlength=len(XX)).astype(float)) for _ in range(800)])
    return sol(np.ones(len(XX)))[1:],np.percentile(B[:,1:],[5,95],0),np.array([sol((keep==q).astype(float))[1:] for q in A.YEARS])
sh=lambda v,lo,hi,yr,k=2:f'{v:+.{k}f} [{lo:+.{k}f}, {hi:+.{k}f}]  '+' '.join(f'{q:+.{k}f}' for q in yr)
print('\n1. DOES A HOT STRETCH LAST? share of (last 12 minus the 38 before) that shows up next event. 0.24 = just 12 more rounds of evidence; higher = real form')
for c,l in enumerate(('approach','tee to green','putting')):
    P=[]; 
    for i in idx:
        i=i[~np.isnan(N[i,c])]; a=L12[i,c]-O38[i,c]; b=N[i,c]-O38[i,c]
        if len(i)>9: a=a-a.mean(); b=b-b.mean(); P.append((a@b,a@a,d['yr'][i[0]]))
    P=np.array(P); f=lambda T:T[:,0].sum()/T[:,1].sum(); B=[f(P[rng.integers(0,len(P),len(P))]) for _ in range(1000)]; print(f'{l:14}',sh(f(P),*np.percentile(B,[5,95]),[f(P[P[:,2]==q]) for q in A.YEARS]))
S={'strokes a round':(d['sg'],2),'top 20 points':(100*(d['t20']-d['p20']),1),'top 10 points':(100*(d['t10']-d['p10']),1)}
print('\n2. BEYOND DATA GOLF: effect of 1 step (1 SD) hotter, range, then each year 2020..2024')
for l,(y,k) in S.items():
    print(l)
    for c in range(4): b,r,q=fit([c],y); print(f'  {names[c]:24}',sh(b[0],r[0,0],r[1,0],q[:,0],k))
print('\n3. STROKES BY TIER');
T=[('top quarter',d['pct']>=.75),('middle half',(d['pct']>=.25)&(d['pct']<.75)),('bottom quarter',d['pct']<.25)]
for c in range(4):
    for l,m in T: b,r,q=fit([c],d['sg'],m); print(f'  {names[c]:24}{l:15}',sh(b[0],r[0,0],r[1,0],q[:,0]))
print('\n4. ALL TOGETHER (approach + putting + 3+; tee to green + putting + 3+), strokes')
for cols in ([0,2,3],[1,2,3]):
    b,r,q=fit(cols,d['sg'])
    for a,c in enumerate(cols): print(f'  {names[c]:24}',sh(b[a],r[0,a],r[1,a],q[:,a]))
    print()
print('overlap between stats (correlation)\n',np.round(np.corrcoef(Z[np.concatenate(idx)].T),2))
print('\n5. CLOSE CALLS: pairs Data Golf has within 0.15 strokes, form at least 1 step apart: how often the hotter golfer had the better first two rounds')
for c in range(4):
    W=[]
    for i in idx:
        a,b=np.triu_indices(len(i),1); a,b=i[a],i[b]; dz=Z[a,c]-Z[b,c]; m=(abs(x[a]-x[b])<.15)&(abs(dz)>=1); g=(d['sg'][a]-d['sg'][b])[m]*np.sign(dz[m]); W.append(((g>0).sum()+.5*(g==0).sum(),m.sum(),d['yr'][i[0]]))
    W=np.array(W); f=lambda T:100*T[:,0].sum()/T[:,1].sum(); B=[f(W[rng.integers(0,len(W),len(W))]) for _ in range(1000)]; print(f'  {names[c]:24} pairs {int(W[:,1].sum()):6}  {f(W):.1f}% [{np.percentile(B,5):.1f}, {np.percentile(B,95):.1f}]  '+' '.join(f'{f(W[W[:,2]==q]):.1f}' for q in A.YEARS))
