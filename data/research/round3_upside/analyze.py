"""Round 3: who goes low more often than Data Golf says? 2020-2024 only.
Agreed stats. Data Golf, last 50 PGA Tour rounds before the event, each round against that day's field: birdie rate, eagle rate, great shots.
Betsperts, previous calendar year's file: scoring chances inside 15 ft (all yardages, by shots), drives over 320. Two round 1-2 leads shown beside them for overlap: driving distance, rounds gaining 3+."""
import sys,io,json,gzip,csv,contextlib,numpy as np
from pathlib import Path
from datetime import date
P=Path(__file__).resolve().parents[1]; sys.path[:0]=[str(P/'round1_blind_spots')]; import analyze as A
sys.path.insert(0,str(P/'dg_vs_experts'))
import importlib.util; sp=importlib.util.spec_from_file_location('names',P/'dg_vs_experts/analyze.py'); M=importlib.util.module_from_spec(sp); sp.loader.exec_module(M); nm=M.nm
with contextlib.redirect_stdout(io.StringIO()): d=A.build()
rng=np.random.default_rng(5); H={}; NM={}
for y in range(2017,2025):
    for e in json.load(gzip.open(A.H/f'rounds/pga_{y}.json.gz')).values():
        q=date.fromisoformat(e['event_completed']).toordinal()
        for i in range(1,5):
            G={}
            for s in e['scores']:
                r=s.get(f'round_{i}'); NM[s['dg_id']]=nm(s['player_name'])
                if r and r.get('birdies') is not None: G.setdefault(r.get('course_num'),[]).append((s['dg_id'],[r['birdies'],r.get('eagles_or_better') or 0,np.nan if r.get('great_shots') is None else r['great_shots'],float((r.get('sg_total') or 0)>=3)]))
            for g in G.values():
                if len(g)<10: continue
                V=np.array([v for _,v in g],float); mu=V.mean(0); mu[3]=0     # against the field that day (3+ is already against the field)
                for (k,_),v in zip(g,V-mu): H.setdefault(k,[]).append((q,i,*v))
H={k:np.array(sorted(v)) for k,v in H.items()}
f=lambda s:float(s.replace(',','')) if s else np.nan; BP={}
for y in range(2019,2024):
    o=P.parent/f'betsperts/views/{y}_full_year'
    for r in csv.DictReader(open(o/'off_the_tee_PGA.csv',encoding='utf-8-sig')):
        if int(r['SL Rds'])>=30: BP.setdefault((y,nm(r['playerName'])),{}).update(d320=f(r['Drives 320+ %']),dist=f(r['Dr Distance']))
    for r in csv.DictReader(open(o/'approach_scoring_opps_PGA.csv',encoding='utf-8-sig')):
        if int(r['SL Rds'])>=30:
            a=[(f(r[b+' Total Shots']),f(r[b+' Scoring Opps i15%'])) for b in ('50-100','101-150','151-175','176-200','201+')]; a=[q for q in a if q[0]==q[0] and q[1]==q[1]]
            BP.setdefault((y,nm(r['playerName'])),{})['i15']=sum(s*p for s,p in a)/sum(s for s,_ in a)
names=['Birdie rate','Eagle rate','Great shots','Chances inside 15 ft (BP)','Drives 320+ (BP)','| Driving distance (BP)','| 3+ rounds']; n=len(d['x']); F=np.full((n,7),np.nan)
for j in range(n):
    h=H.get(int(d['id'][j]))
    if h is not None:
        h=h[h[:,0]<d['end'][j]-3][-50:]
        if len(h)==50 and h[-1,0]>d['end'][j]-365:
            F[j,[0,1,6]]=h[:,[2,3,5]].mean(0); g=h[~np.isnan(h[:,4]),4]
            if len(g)>=30: F[j,2]=g.mean()
    b=BP.get((int(d['yr'][j])-1,NM.get(int(d['id'][j]))),{}); F[j,3:6]=[b.get(k,np.nan) for k in('i15','d320','dist')]
E=d['ev'].astype(int); idx=[np.where(E==i)[0] for i in range(E.max()+1)]; Z=np.full_like(F,np.nan)
for i in idx:
    for c in range(7):
        k=i[~np.isnan(F[i,c])]
        if len(k)>=20 and F[k,c].std()>0: Z[k,c]=(F[k,c]-F[k,c].mean())/F[k,c].std()
x=d['x'].copy()
for h in (0,1): m=d['hascut']==h; x[m]*=(x[m]@d['sg'][m])/(x[m]@x[m])
def fit(cols,y,p,mask=None):                                # holds Data Golf's rating and its own odds fixed
    XX=[];XY=[];yr=[]; ok=~np.isnan(Z[:,cols]).any(1)
    for i in idx:
        i=i[ok[i]&(True if mask is None else mask[i])]
        if len(i)<10: continue
        X=np.c_[x[i],p[i],x[i]**2,Z[i][:,cols]]; X=X-X.mean(0); t=y[i]-y[i].mean(); XX.append(X.T@X); XY.append(X.T@t); yr.append(d['yr'][i[0]])
    XX,XY,yr=np.array(XX),np.array(XY),np.array(yr); s=lambda w:np.linalg.lstsq(np.einsum('i,ijk',w,XX),w@XY,rcond=None)[0][3:]
    B=np.array([s(np.bincount(rng.integers(0,len(XX),len(XX)),minlength=len(XX)).astype(float)) for _ in range(500)])
    return s(np.ones(len(XX))),np.percentile(B,[5,95],0),np.array([s((yr==q).astype(float)) for q in A.YEARS]),len(XX)
Y=[('strokes a round',d['sg'],d['p20'],2),('top 20 points',100*(d['t20']-d['p20']),d['p20'],1),('top 10 points',100*(d['t10']-d['p10']),d['p10'],1),('made cut points (cut events)',np.where(d['hascut']==1,100*(d['cut']-d['pc']),0),d['pc'],1)]
if __name__=='__main__':
    print('coverage',{names[c]:int((~np.isnan(Z[:,c])).sum()) for c in range(7)},'of',n)
    print('\n1. EFFECT OF 1 STEP (1 SD) MORE, beyond Data Golf; range; each year 2020..2024')
    for l,y,p,k in Y:
        print(l)
        for c in range(7): b,r,q,_=fit([c],y,p,None if 'cut' not in l else d['hascut']==1); print(f'  {names[c]:28}{b[0]:+.{k}f} [{r[0,0]:+.{k}f}, {r[1,0]:+.{k}f}]  '+' '.join(f'{v:+.{k}f}' for v in q[:,0]))
    print('\n2. TOP 20 POINTS BY TIER')
    for c in range(5):
        for l,m in (('top quarter',d['pct']>=.75),('middle half',(d['pct']>=.25)&(d['pct']<.75)),('bottom quarter',d['pct']<.25)): b,r,q,_=fit([c],Y[1][1],Y[1][2],m); print(f'  {names[c]:28}{l:15}{b[0]:+.1f} [{r[0,0]:+.1f}, {r[1,0]:+.1f}]  '+' '.join(f'{v:+.1f}' for v in q[:,0]))
    k=~np.isnan(Z).any(1); print('\n3. OVERLAP (correlation)\n',np.round(np.corrcoef(Z[k].T),2))
    print('\n4. TOGETHER, top 20 and top 10 points')
    for cols in ([4,5],[0,2,4],[0,4,6]):
        for l,y,p,_ in Y[1:3]: b,r,q,_=fit(cols,y,p); print(' ',l,'; '.join(f'{names[c]} {b[a]:+.1f} [{r[0,a]:+.1f}, {r[1,a]:+.1f}]' for a,c in enumerate(cols)))
