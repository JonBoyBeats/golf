"""Year-by-year look at the round 1 leads."""
import io,contextlib,numpy as np,analyze as A
with contextlib.redirect_stdout(io.StringIO()): d=A.build()
x=d['x'].copy()
for h in (0,1): m=d['hascut']==h; x[m]*=(x[m]@d['sg'][m])/(x[m]@x[m])
res=d['sg']-x; r20=100*(d['t20']-d['p20']); r10=100*(d['t10']-d['p10']); r20-=r20.mean(); r10-=r10.mean(); rc=100*(d['cut']-d['pc']); c=d['hascut']==1
E=d['ev'].astype(int); rng=np.random.default_rng(3); idx=[np.where(E==i)[0] for i in range(E.max()+1)]
def diff(name,v,a,b,ok=None):
    ok=np.ones(len(v),bool) if ok is None else ok; a=a&ok; b=b&ok
    S=np.array([[v[i][a[i]].sum(),a[i].sum(),v[i][b[i]].sum(),b[i].sum()] for i in idx]); f=lambda T:T[0]/T[1]-T[2]/T[3]
    B=[f(S[rng.integers(0,len(S),len(S))].sum(0)) for _ in range(2000)]; yr=np.array([d['yr'][i[0]] for i in idx])
    print(f'{name}: {f(S.sum(0)):+.2f} [{np.percentile(B,5):+.2f}, {np.percentile(B,95):+.2f}]  by year '+' '.join(f'{f(S[yr==y].sum(0)):+.2f}' for y in A.YEARS))
wk,lay=d['off']<1.5,(d['off']>=4.5)&(d['off']<8.5); full=d['n']>50
diff('played last week minus 4-7 weeks off, SG a round (51+ rounds)',res,wk,lay,full); diff('  same, made cut points',rc,wk,lay,full&c); diff('  same, top 20 points',r20,wk,lay,full)
diff('played last week minus 2-3 weeks off, SG a round (51+ rounds)',res,wk,(d['off']>=2.5)&(d['off']<4.5),full)
s,l=d['dpct']<.4,d['dpct']>=.4
diff('longer 60% minus shortest 40%, top 20 points',r20,l,s); diff('  same, top 10 points',r10,l,s); diff('  same, SG a round',res,l,s); diff('  same, top half of field, top 20 points',r20,l,s,d['pct']>=.5)
n=(d['n']>50)&(d['n']<=100); diff('51-100 rounds minus 101+, SG a round',res,n,d['n']>100); diff('  same, made cut points',rc,n,d['n']>100,c)
g=[]
for i in idx: q=np.sort(x[i]); g.append((np.quantile(q,.75)-np.quantile(q,.25),np.quantile(q,.95)-np.quantile(q,.5)))
print('Data Golf gap, strokes a round: 75th to 25th percentile golfer %.2f; 95th to 50th %.2f'%tuple(np.mean(g,0)))
