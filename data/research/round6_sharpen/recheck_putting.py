"""Is short putting just good putting overall? Beside last year's SG putting; plus the two short ranges averaged, by tier, and overlap with the form pieces."""
import io,contextlib,importlib.util,csv,numpy as np
from pathlib import Path
s=importlib.util.spec_from_file_location('r6',Path(__file__).resolve().parent/'analyze.py'); M=importlib.util.module_from_spec(s)
with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(M)
R,d,n=M.R,M.d,M.n; SP={}
for y in range(2019,2024):
    for r in csv.DictReader(open(M.P.parent/f'betsperts/views/{y}_full_year/putting_PGA.csv',encoding='utf-8-sig')):
        if int(r['SL Rds'])>=30: SP[y,R.nm(r['playerName'])]=R.f(r['SG:P'])
sp=np.array([SP.get((int(d['yr'][j])-1,R.NM.get(int(d['id'][j]))),np.nan) for j in range(n)]); sh=M.Z[:,7]+M.Z[:,8]; Z=np.full((n,5),np.nan)
for i in R.idx:
    for c,v in ((0,sh),(1,sp)):
        k=i[~np.isnan(v[i])]
        if len(k)>=20: Z[k,c]=(v[k]-v[k].mean())/v[k].std()
Z[:,2]=M.Z[:,1]; Z[:,3]=M.Z[:,3]; Z[:,4]=M.Z[:,7]; R.Z=Z; T=[('top quarter',d['pct']>=.75),('middle half',(d['pct']>=.25)&(d['pct']<.75)),('bottom quarter',d['pct']<.25)]
print('short putting (3-10 ft) vs SG putting overlap',round(np.corrcoef(Z[~np.isnan(Z[:,:2]).any(1)][:,:2].T)[0,1],2))
Y=M.Y+[('top 10 points',100*(d['t10']-d['p10']),d['p10'],1,None)]
for l,y,p,k,m in Y:
    print(l); print('  short putting 3-10 ft      ',M.s(R.fit([0],y,p,m),k)); print('  SG putting last year       ',M.s(R.fit([1],y,p,m),k)); f=R.fit([0,1],y,p,m); print('  short beside SG putting    ',M.s(f,k)); f=R.fit([0,2,3],y,p,m); print('  short beside both form pieces',M.s(f,k)); print('  3-5 ft beside SG putting   ',M.s(R.fit([4,1],y,p,m),k))
    if l.startswith(('made','top 20')):
        for t,w in T: print('   ',t,M.s(R.fit([0],y,p,w if m is None else m&w),k))
