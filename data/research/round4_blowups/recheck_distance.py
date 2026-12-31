"""Are the round 4 leads just short hitters? Same test with driving distance (Betsperts, prior year) held fixed too."""
import io,contextlib,importlib.util,numpy as np
from pathlib import Path
s=importlib.util.spec_from_file_location('r4',Path(__file__).resolve().parent/'analyze.py'); M=importlib.util.module_from_spec(s)
with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(M)
R=M.R; F=R.F[:,5]; D=np.full(len(F),np.nan)
for i in R.idx:
    k=i[~np.isnan(F[i])]
    if len(k)>=20: D[k]=(F[k]-F[k].mean())/F[k].std()
Z=np.c_[M.Z,D]; R.Z=Z; ok=~np.isnan(Z[:,[0,3,5]]).any(1); print('overlap with driving distance:',{M.names[c]:round(float(np.corrcoef(Z[ok,c],D[ok])[0,1]),2) for c in range(4)})
P10=100*(M.d['t10']-M.d['p10']); T=[M.Y[3],('top 10 points',P10,M.d['p10'],1,None),M.Y[0],M.Y[1]]
for l,y,p,k,m in T:
    m=np.ones(len(D),bool) if m is None else m; print(l)
    for c,w,wl in ((0,m,'all courses'),(0,m&M.heavy,'penalty-heavy'),(0,m&M.other,'other courses'),(3,m,'all courses'),(3,m&M.heavy,'penalty-heavy'),(1,m&M.heavy,'penalty-heavy')):
        a=R.fit([c],y,p,w&ok); b,r,q,_=R.fit([c,5],y,p,w&ok); print(f'  {M.names[c]:20}{wl:14} alone {a[0][0]:+.1f} | beside distance {b[0]:+.1f} [{r[0,0]:+.1f}, {r[1,0]:+.1f}] '+' '.join(f'{v:+.1f}' for v in q[:,0])+f' | distance {b[1]:+.1f} [{r[0,1]:+.1f}, {r[1,1]:+.1f}]')
