"""Jon's two reads on the round 1 leads, 2020-2024: (a) is 'played last week' the non-signature crowd? (b) are 51-100 round golfers grinders from other tours?"""
import io,contextlib,json,gzip,numpy as np,analyze as A
from datetime import date
T={}                                                       # golfer -> (date, rounds, tour)
for f in sorted((A.H/'rounds').glob('*.gz')):
    t,y=f.name.split('.')[0].split('_')
    if int(y)>2024: continue
    for e in json.load(gzip.open(f)).values():
        if not isinstance(e,dict) or 'scores' not in e: continue
        q=date.fromisoformat(e['event_completed']).toordinal()
        for s in e['scores']: T.setdefault(s['dg_id'],[]).append((q,sum(1 for i in range(1,5) if s.get(f'round_{i}')),t))
extra=[]; orig=A.rd                                        # rebuild the same rows with golfer ids
src=open(A.__file__).read().replace("rows.append((ND","IDS.append((x['dg_id'],end)); rows.append((ND").replace("            if len(rows)<40:","            if len(rows)<40: del IDS[len(IDS)-len(rows):]\n            if len(rows)<40:")
ns={'__name__':'m','__file__':A.__file__,'IDS':[]}; exec(compile(src,'a','exec'),ns)
with contextlib.redirect_stdout(io.StringIO()): d=ns['build']()
I=ns['IDS']; assert len(I)==len(d['x'])
x=d['x'].copy()
for h in (0,1): m=d['hascut']==h; x[m]*=(x[m]@d['sg'][m])/(x[m]@x[m])
res=d['sg']-x; rc=100*(d['cut']-d['pc']); rc[d['hascut']==0]=np.nan
oth=[];busy=[];old=[]
for g,end in I:
    p=[h for h in T.get(g,[]) if h[0]<end-3]; w=[h for h in p if h[0]>end-734]; n=sum(h[1] for h in w)
    oth.append(sum(h[1] for h in w if h[2] in('kft','euro'))/n if n else np.nan); busy.append(sum(1 for h in p if h[0]>end-70)); old.append(sum(h[1] for h in p if h[2]=='pga' and h[0]<=end-734))
oth,busy,old=map(np.array,(oth,busy,old)); E=d['ev'].astype(int); yr=d['yr']; rng=np.random.default_rng(3); idx=[np.where(E==i)[0] for i in range(E.max()+1)]; ey=np.array([yr[i[0]] for i in idx])
def diff(name,v,a,b):
    ok=~np.isnan(v); a=a&ok; b=b&ok; v=np.nan_to_num(v); S=np.array([[v[i][a[i]].sum(),a[i].sum(),v[i][b[i]].sum(),b[i].sum()] for i in idx]); f=lambda T:T[0]/T[1]-T[2]/T[3] if T[1] and T[3] else np.nan
    B=[f(S[rng.integers(0,len(S),len(S))].sum(0)) for _ in range(1500)]; print(f'{name:58} n {a.sum():5} vs {b.sum():5}  {f(S.sum(0)):+.2f} [{np.nanpercentile(B,5):+.2f}, {np.nanpercentile(B,95):+.2f}]  '+' '.join(f'{f(S[ey==y].sum(0)):+.2f}' for y in A.YEARS))
wk,off=d['off']<1.5,(d['off']>=2.5)&(d['off']<8.5); full=d['n']>50; top=d['pct']>=.75
print('(a) played last week minus 2-7 weeks off, SG a round vs Data Golf; by year 2020..2024')
diff('everyone, 51+ rounds',res,wk&full,off&full); diff('top quarter of the field',res,wk&full&top,off&full&top); diff('other three quarters',res,wk&full&~top,off&full&~top)
for l,m in (('2020-22, before signature events',yr<=2022),('2023-24, signature era',yr>=2023)): diff('  '+l+', top quarter',res,wk&full&top&m,off&full&top&m); diff('  '+l+', the rest',res,wk&full&~top&m,off&full&~top&m)
diff('heavy schedule (6+ events in 10 weeks) minus 3 or fewer, rest',res,(busy>=6)&full&~top,(busy<=3)&full&~top)
print('(b) against golfers with 101+ rounds'); mid=(d['n']>50)&(d['n']<=100); reg=d['n']>100
diff('51-100 rounds, half or more on Korn Ferry/DP World',res,mid&(oth>=.5),reg); diff('51-100, mostly PGA Tour/LIV',res,mid&(oth<.5),reg)
diff('51-100, new (under 50 earlier PGA Tour rounds since 2017)',res,mid&(old<50),reg); diff('51-100, established (50+ earlier)',res,mid&(old>=50),reg)
diff('  same, new: made cut points',rc,mid&(old<50),reg); diff('  same, established: made cut points',rc,mid&(old>=50),reg)
