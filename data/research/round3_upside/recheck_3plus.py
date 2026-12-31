"""Round 2's '3+ rounds in the last 12' and tee to green form, put through round 3's stricter test (also holds Data Golf's own odds fixed)."""
import io,contextlib,importlib.util,numpy as np
from pathlib import Path
def load(n,p):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
H=Path(__file__).resolve().parent; R3=load('r3',H/'analyze.py'); R2=load('r2',H.parent/'round2_form/analyze.py')
assert (R3.d['id']==R2.d['id']).all()
S=R3.Z[:,6].copy(); R3.Z=np.c_[R2.Z[:,3],S,R2.Z[:,1]]
for l,y,p,k in R3.Y:
    print(l); m=R3.d['hascut']==1 if 'cut' in l else None
    for t,c in (('3+ in last 12',[0]),('tee to green 12 vs 50',[2]),('3+ last 12 beside 3+ last 50 and tee to green',[0,1,2])):
        b,r,q,_=R3.fit(c,y,p,m); print('  '+t+': '+' | '.join(f'{b[a]:+.{k}f} [{r[0,a]:+.{k}f}, {r[1,a]:+.{k}f}] '+' '.join(f'{v:+.{k}f}' for v in q[:,a]) for a in range(len(c))))
