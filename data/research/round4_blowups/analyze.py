"""Round 4: who blows up more, or less, than Data Golf says? 2020-2024 only. Every stat is turned so + means SAFER.
Agreed stats: double bogeys and poor shots (Data Golf, last 50 rounds, against that day's field); 3-putt % and good drive % (Betsperts, previous calendar year).
Then the same four at penalty-heavy courses: top third of events by penalties a round, labelled only from earlier years at that course.
A blowup = a round 4+ strokes worse than the field in rounds 1-2."""
import io,json,gzip,csv,contextlib,importlib.util,numpy as np
from pathlib import Path
from datetime import date
P=Path(__file__).resolve().parents[1]; sp=importlib.util.spec_from_file_location('r3',P/'round3_upside/analyze.py'); R=importlib.util.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(R)
d=R.d; n=len(d['x']); H={}; BAD={}; CR={}
for y in range(2017,2025):
    for e in json.load(gzip.open(R.A.H/f'rounds/pga_{y}.json.gz')).values():
        q=date.fromisoformat(e['event_completed']).toordinal()
        for i in range(1,5):
            G={}
            for s in e['scores']:
                r=s.get(f'round_{i}')
                if not r: continue
                if i<3 and r.get('sg_total') is not None: BAD.setdefault((s['dg_id'],q),[]).append(r['sg_total']<=-4)
                if i<3: CR.setdefault((s['dg_id'],q),set()).add(r.get('course_num'))
                if r.get('doubles_or_worse') is not None: G.setdefault(r.get('course_num'),[]).append((s['dg_id'],[r['doubles_or_worse'],np.nan if r.get('poor_shots') is None else r['poor_shots']]))
            for g in G.values():
                if len(g)<10: continue
                V=np.array([v for _,v in g],float); V=V-V.mean(0)
                for (k,_),v in zip(g,V): H.setdefault(k,[]).append((q,i,*v))
H={k:np.array(sorted(v)) for k,v in H.items()}; BP={}
for y in range(2019,2024):
    for v,c in (('putting','3-Putt %'),('off_the_tee','Good Drive %')):
        for r in csv.DictReader(open(P.parent/f'betsperts/views/{y}_full_year/{v}_PGA.csv',encoding='utf-8-sig')):
            if int(r['SL Rds'])>=30: BP.setdefault((y,R.nm(r['playerName'])),{})[c]=R.f(r[c])
CT=json.load(open(P.parent/'datagolf/course_table_by_year.json')); F=np.full((n,4),np.nan); bad=np.full(n,np.nan); pen=np.full(n,np.nan)
for j in range(n):
    g,e,y=int(d['id'][j]),d['end'][j],int(d['yr'][j]); h=H.get(g)
    if h is not None:
        h=h[h[:,0]<e-3][-50:]
        if len(h)==50 and h[-1,0]>e-365:
            F[j,0]=-h[:,2].mean(); q=h[~np.isnan(h[:,3]),3]
            if len(q)>=30: F[j,1]=-q.mean()
    b=BP.get((y-1,R.NM.get(g)),{}); F[j,2]=-b.get('3-Putt %',np.nan); F[j,3]=b.get('Good Drive %',np.nan)
    if (g,e) in BAD: bad[j]=any(BAD[g,e])
    p=[np.mean([r['adj_penalties'] for r in CT.get(str(c),[]) if int(r['tournament_year'])<y and r.get('adj_penalties') is not None] or [np.nan]) for c in CR.get((g,e),())]; pen[j]=np.mean(p) if p else np.nan
Z=np.full_like(F,np.nan); ep=np.full(len(R.idx),np.nan)
for a,i in enumerate(R.idx):
    ep[a]=np.nanmean(pen[i]) if (~np.isnan(pen[i])).mean()>.5 else np.nan
    for c in range(4):
        k=i[~np.isnan(F[i,c])]
        if len(k)>=20 and F[k,c].std()>0: Z[k,c]=(F[k,c]-F[k,c].mean())/F[k,c].std()
cutq=np.nanquantile(ep,2/3); E=d['ev'].astype(int); heavy=ep[E]>=cutq; other=ep[E]<cutq
names=['Fewer double bogeys','Fewer poor shots','Fewer 3-putts (BP)','Good drive % (BP)','All four, equal parts']; Z=np.c_[Z,Z.mean(1)]; R.Z=Z; hc=d['hascut']==1; fin=~np.isnan(bad)
Y=[('made cut points',R.Y[3][1],d['pc'],1,hc),('blowup round, points (minus = fewer)',100*np.nan_to_num(bad),d['pc'],1,fin),('strokes a round',d['sg'],d['p20'],2,None),('top 20 points',R.Y[1][1],d['p20'],1,None)]
if __name__=='__main__':
    print('coverage',{names[c]:int((~np.isnan(Z[:,c])).sum()) for c in range(5)},'of',n,'| share with a blowup round %.1f%%'%(100*np.nanmean(bad)))
    print('events with a penalty label',int((~np.isnan(ep)).sum()),'heavy',int((ep>=cutq).sum()),'cutoff',round(cutq,2))
    lab={}
    for a,i in enumerate(R.idx):
        if ep[a]>=cutq: lab[a]=ep[a]
    s=lambda b,r,q,k:f'{b[0]:+.{k}f} [{r[0,0]:+.{k}f}, {r[1,0]:+.{k}f}]  '+' '.join(f'{v:+.{k}f}' for v in q[:,0])
    print('\n1. ONE STEP (1 SD) SAFER, beyond Data Golf; range; each year 2020..2024')
    for l,y,p,k,m in Y:
        print(l); [print(f'  {names[c]:24}',s(*R.fit([c],y,p,m)[:3],k)) for c in range(5)]
    print('\n2. BY COURSE: penalty-heavy vs the rest')
    for l,y,p,k,m in Y:
        print(l); m=np.ones(n,bool) if m is None else m
        for c in range(5): h=R.fit([c],y,p,m&heavy); o=R.fit([c],y,p,m&other); print(f'  {names[c]:24} heavy {s(*h[:3],k)} (events {h[3]}) | rest {o[0][0]:+.{k}f} [{o[1][0,0]:+.{k}f}, {o[1][1,0]:+.{k}f}]')
    print('\n3. BY TIER, made cut points')
    T=[('top quarter',d['pct']>=.75),('middle half',(d['pct']>=.25)&(d['pct']<.75)),('bottom quarter',d['pct']<.25)]
    for c in range(4):
        for l,m in T: print(f'  {names[c]:24}{l:15}',s(*R.fit([c],Y[0][1],Y[0][2],hc&m)[:3],1))
    k=~np.isnan(Z).any(1); print('\n4. OVERLAP\n',np.round(np.corrcoef(Z[k,:4].T),2),'\n with Data Golf rating',[round(np.corrcoef(Z[k,c],R.x[k])[0,1],2) for c in range(4)])
