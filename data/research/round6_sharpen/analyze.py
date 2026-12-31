"""Round 6: sharpen. 2020-2024 only. Agreed: (1) form adjusted for field strength, (2) tee time waves, (3) short game by lie, (4) putting by distance.
(3) and (4) use Betsperts' previous calendar year, golfers with 30+ tracked rounds."""
import io,json,gzip,csv,contextlib,importlib.util,re,numpy as np
from pathlib import Path
from datetime import date
P=Path(__file__).resolve().parents[1]; sp=importlib.util.spec_from_file_location('r3',P/'round3_upside/analyze.py'); R=importlib.util.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(R)
d=R.d; n=len(d['x']); rng=np.random.default_rng(9); EV=[]
for y in range(2017,2025):
    for e in json.load(gzip.open(R.A.H/f'rounds/pga_{y}.json.gz')).values(): EV.append((date.fromisoformat(e['event_completed']).toordinal(),e))
EV.sort(key=lambda t:t[0]); H={}; FS={}
for q,e in EV:                                              # walk forward in time: each field is rated only on what came before
    def rate(g): h=[r[4] for r in H.get(g,[])[-100:]]; return (sum(h)-1.0*20)/(len(h)+20)
    f=np.mean([rate(s['dg_id']) for s in e['scores']]); FS[q,str(e['event_id'])]=f; new=[]
    for s in e['scores']:
        for i in range(1,5):
            r=s.get(f'round_{i}')
            if r and r.get('sg_total') is not None: new.append((s['dg_id'],(q,i,np.nan if r.get('sg_t2g') is None else r['sg_t2g'],r['sg_total'],r['sg_total']+f,f)))
    for g,r in new: H.setdefault(g,[]).append(r)
fv=np.array(list(FS.values())); H={k:np.array(v) for k,v in H.items()}
F=np.full((n,11),np.nan); C=['Scrambling Rough %','Scrambling Short Grass %','Sand Saves %','3-5 ft','5-10 ft','10-15 ft','25+ ft']; BP={}
for y in range(2019,2024):
    for v in ('around_green_shot_types','putting_ranges'):
        for r in csv.DictReader(open(P.parent/f'betsperts/views/{y}_full_year/{v}_PGA.csv',encoding='utf-8-sig')):
            if int(r['SL Rds'])>=30: BP.setdefault((y,R.nm(r['playerName'])),{}).update({c:R.f(r[c]) for c in C if c in r})
for j in range(n):
    h=H.get(int(d['id'][j])); e=d['end'][j]
    if h is not None:
        h=h[(h[:,0]<e-3)&~np.isnan(h[:,2])][-50:]
        if len(h)==50 and h[-12,0]>=e-270: a=h[-12:]; F[j,:4]=a[:,2].mean()-h[:,2].mean(),(a[:,2]+a[:,5]).mean()-(h[:,2]+h[:,5]).mean(),(a[:,3]>=3).mean(),(a[:,4]>=3).mean()
    b=BP.get((int(d['yr'][j])-1,R.NM.get(int(d['id'][j]))),{}); F[j,4:]=[b.get(c,np.nan) for c in C]
Z=np.full_like(F,np.nan)
for i in R.idx:
    for c in range(11):
        k=i[~np.isnan(F[i,c])]
        if len(k)>=20 and F[k,c].std()>0: Z[k,c]=(F[k,c]-F[k,c].mean())/F[k,c].std()
R.Z=Z; hc=d['hascut']==1; names=['Tee to green form, raw','Tee to green form, field adjusted','3+ rounds last 12, raw','3+ rounds last 12, field adjusted']+['Scrambling, rough','Scrambling, short grass','Sand saves','Putts 3-5 ft','Putts 5-10 ft','Putts 10-15 ft','Putts 25+ ft']
Y=[('strokes a round',d['sg'],d['p20'],2,None),('top 20 points',R.Y[1][1],d['p20'],1,None),('made cut points',R.Y[3][1],d['pc'],1,hc)]
s=lambda f,k,a=0:f'{f[0][a]:+.{k}f} [{f[1][0,a]:+.{k}f}, {f[1][1,a]:+.{k}f}]  '+' '.join(f'{v:+.{k}f}' for v in f[2][:,a])
if __name__=='__main__':
    print('field strength, strokes a round: weakest tenth %.2f, middle %.2f, strongest tenth %.2f'%tuple(np.quantile(fv[len(fv)//4:],[.1,.5,.9])))
    print('coverage: form',int((~np.isnan(Z[:,0])).sum()),'short game',int((~np.isnan(Z[:,4])).sum()),'putting',int((~np.isnan(Z[:,8])).sum()))
    for l,y,p,k,m in Y:
        print('\n'+l+' per step; range; each year 2020..2024')
        for c in range(11): print(f'  {names[c]:36}',s(R.fit([c],y,p,m),k))
        for a,b in ((1,0),(3,2)): t=R.fit([a,b],y,p,m); print(f'  side by side: adjusted {s(t,k)} | raw {t[0][1]:+.{k}f} [{t[1][0,1]:+.{k}f}, {t[1][1,1]:+.{k}f}]')
    print('\nDO THEY REPEAT? same golfer, one year to the next (40+ tracked rounds in both); 1 = perfectly')
    for v,cs in (('around_green_shot_types',C[:3]),('putting_ranges',C[3:]),('putting',['SG:P'])):
        T={y:{R.nm(r['playerName']):r for r in csv.DictReader(open(P.parent/f'betsperts/views/{y}_full_year/{v}_PGA.csv',encoding='utf-8-sig')) if int(r['SL Rds'])>=40} for y in range(2019,2024)}
        for c in cs: q=[np.corrcoef(np.array([(R.f(T[y][g][c]),R.f(T[y+1][g][c])) for g in T[y] if g in T[y+1]]).T)[0,1] for y in range(2019,2023)]; print(f'  {c:26}{np.mean(q):+.2f}  '+' '.join(f'{v:+.2f}' for v in q))
    print('\nTEE TIMES: 120+ golfers, one course, golfers who drew opposite halves on Thursday and Friday')
    def mins(t): m=re.match(r'(\d+):(\d+)\s*([ap])m',t or '',re.I); return None if not m else (int(m[1])%12+(12 if m[3].lower()=='p' else 0))*60+int(m[2])
    TT={}
    for q,e in EV:
        for i in (1,2):
            v={g['dg_id']:mins(g[f'round_{i}'].get('teetime')) for g in e['scores'] if g.get(f'round_{i}')}; v={k:x for k,x in v.items() if x is not None}
            if len(v)<100 or len({g[f'round_{i}'].get('course_num') for g in e['scores'] if g.get(f'round_{i}')})>1: continue
            md=np.median(list(v.values())); [TT.setdefault((k,q),{}).__setitem__(i,bool(x<md)) for k,x in v.items()]
    x=R.x; res=d['sg']-x; G=[];V=[];YR=[];cu=[]
    for i in R.idx:
        if len(i)<115: continue
        w=[TT.get((int(d['id'][j]),d['end'][j]),{}) for j in i]; el=np.array([t.get(1) is True and t.get(2) is False for t in w]); le=np.array([t.get(1) is False and t.get(2) is True for t in w])
        if min(el.sum(),le.sum())<35: continue
        a,b=res[i][el],res[i][le]; G.append(a.mean()-b.mean()); V.append(a.var(ddof=1)/len(a)+b.var(ddof=1)/len(b)); YR.append(d['yr'][i[0]]); cu.append(100*((d['cut']-d['pc'])[i][el].mean()-(d['cut']-d['pc'])[i][le].mean()))
    G,V,YR,cu=map(np.array,(G,V,YR,cu)); B=[rng.choice(G,len(G)).mean() for _ in range(2000)]
    print(f'  events {len(G)}; early-late minus late-early: {G.mean():+.2f} strokes a round [{np.percentile(B,5):+.2f}, {np.percentile(B,95):+.2f}]  '+' '.join(f'{G[YR==y].mean():+.2f}' for y in range(2020,2025))+f' | made cut {cu.mean():+.1f} points')
    print(f'  typical size of the true draw gap either way: {max(0,G.var(ddof=1)-V.mean())**.5:.2f} strokes a round; biggest seen {G[np.argmax(abs(G))]:+.2f}')
