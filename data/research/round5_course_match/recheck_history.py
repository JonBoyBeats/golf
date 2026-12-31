"""Course history lead: is it experience at the course, and does it hold for top 10s, by tier and by how much history there is?"""
import io,contextlib,importlib.util,numpy as np
from pathlib import Path
s=importlib.util.spec_from_file_location('r5',Path(__file__).resolve().parent/'analyze.py'); M=importlib.util.module_from_spec(s)
with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(M)
R,d,n=M.R,M.d,M.n; H=M.Z[:,4].copy(); N=np.full(n,np.nan)
for i in R.idx:
    for j in i:
        g=M.SG.get(int(d['id'][j])); cs=M.CR.get(('g',int(d['id'][j]),d['end'][j]),())
        if g is not None: g=g[g[:,0]<d['end'][j]-3]; N[j]=np.isin(g[:,1],list(cs)).sum()
X=np.full(n,np.nan)
for i in R.idx:
    k=i[~np.isnan(H[i])]
    if len(k)>=20: X[k]=M.z(np.log(N[k]))
R.Z=np.c_[H,X]; p10=100*(d['t10']-d['p10']); T20=M.Y[1]
def show(t,c,y,p,m=None,a=0,k=1): f=R.fit(c,y,p,m); print(f'{t:46}',M.s(*f[:3],k,a))
show('top 20, better here than elsewhere',[0],T20[1],T20[2]); show('  beside rounds played here',[0,1],T20[1],T20[2]); show('  rounds played here itself',[0,1],T20[1],T20[2],None,1); show('top 10',[0],p10,d['p10'])
for t,m in (('4-8 rounds here',N<=8),('9+ rounds here',N>=9),('top quarter of field',d['pct']>=.75),('middle half',(d['pct']>=.25)&(d['pct']<.75)),('bottom quarter',d['pct']<.25)): show('top 20, '+t,[0],T20[1],T20[2],m)
rng=np.random.default_rng(1); 
E=d['ev'].astype(int); hi=np.zeros(n,bool); lo=hi.copy()
for i in R.idx:
    k=i[~np.isnan(H[i])]
    if len(k)>=20: q=np.quantile(H[k],[.2,.8]); hi[k]=H[k]>=q[1]; lo[k]=H[k]<=q[0]
for t,m in (('best fifth',hi),('worst fifth',lo)): print(f'{t}: n {m.sum()}, finished top 20 {100*d["t20"][m].mean():.1f}%, Data Golf said {100*d["p20"][m].mean():.1f}%')
