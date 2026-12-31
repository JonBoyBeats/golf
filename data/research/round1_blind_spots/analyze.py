"""Round 1: where does Data Golf miss? 2020-2024 only. Agreed cuts: tier, little data, long/short hitters, time off."""
import json,gzip,sys
from pathlib import Path
from datetime import date
from statistics import NormalDist
import numpy as np
H=Path(__file__).resolve().parents[2]/'datagolf/history'; YEARS=range(2020,2025); ND=NormalDist(); rng=np.random.default_rng(7)
MODEL=sys.argv[1] if len(sys.argv)>1 else 'baseline_history_fit'
SD=2.75      # Data Golf's published typical round-to-round spread
def rd(p): return json.load(gzip.open(p))
D=date.fromisoformat
def rounds():
    ev={}; hist={}
    for f in sorted((H/'rounds').glob('*.gz')):
        t,y=f.name.split('.')[0].split('_')
        if int(y)>max(YEARS): continue                      # 2025 and 2026 stay closed
        for e in rd(f).values():
            if not isinstance(e,dict) or 'scores' not in e: continue
            d=D(e['event_completed']).toordinal()
            if t=='pga': ev[int(y),str(e['event_id'])]=e
            R=[s[f'round_{i}'] for s in e['scores'] for i in range(1,5) if s.get(f'round_{i}')]
            dd=[r['driving_dist'] for r in R if r.get('driving_dist')]; m=np.mean(dd) if t=='pga' and dd else None
            for s in e['scores']:
                r=[s[f'round_{i}'] for i in range(1,5) if s.get(f'round_{i}')]
                q=[x['driving_dist']-m for x in r if m and x.get('driving_dist')]
                hist.setdefault(s['dg_id'],[]).append((d,len(r),sum(q),len(q)))
    for v in hist.values(): v.sort()
    return ev,hist
def build():
    ev,hist=rounds(); out=[]; skipped=[]
    for y in YEARS:
        for f in sorted((H/'predictions').glob(f'{y}_*.gz')):
            P=rd(f); k=(y,f.name.split('.')[0].split('_')[1])
            if k not in ev or not P.get(MODEL): skipped.append((k,P.get('event_name'))); continue
            e=ev[k]; pos={}
            for s in e['scores']:
                q=s['fin_text'].lstrip('T'); q.isdigit() and pos.__setitem__(int(q),pos.get(int(q),0)+1)
            share=lambda q,c:min(1,max(0,c-q+1)/pos[q])          # ties split the last places, like Data Golf's chances (they sum to 20)
            nocut=min(x['make_cut'] if x['make_cut'] is not None else 1 for x in P[MODEL])>.999
            r3=np.mean([bool(s.get('round_3')) for s in e['scores'] if s.get('round_2')]); cr='round_4' if r3>.8 else 'round_3'   # 54-hole cuts show up in round 4
            sc={s['dg_id']:s for s in e['scores']}; end=D(e['event_completed']).toordinal(); rows=[]
            for x in P[MODEL]:
                s=sc.get(x['dg_id'])
                if not s or not s.get('round_1') or not s.get('round_2') or x.get('top_20') is None: continue
                a,b=s['round_1'].get('sg_total'),s['round_2'].get('sg_total')
                if a is None or b is None: continue
                past=[h for h in hist.get(x['dg_id'],[]) if end-734<h[0]<end-3]
                n=sum(h[1] for h in past); dn=sum(h[3] for h in past); fin=s['fin_text'].lstrip('T')
                rows.append((ND.inv_cdf(min(max(x['top_20'] if nocut else x['make_cut'],.002),.998)),(a+b)/2,x['top_20'],x['top_10'],x['make_cut'],
                    share(int(fin),20) if fin.isdigit() else 0,share(int(fin),10) if fin.isdigit() else 0,bool(s.get(cr)),n,
                    sum(h[2] for h in past)/dn if dn>=12 else np.nan,(end-3-past[-1][0])/7 if past else np.nan,x['dg_id'],end))
            if len(rows)<40: skipped.append((k,P.get('event_name'),len(rows))); continue
            A=np.array(rows,float); o=dict(zip('x sg p20 p10 pc t20 t10 cut n dist off id end'.split(),A.T)); o['ev']=np.full(len(A),len(out)); o['yr']=np.full(len(A),y)
            o['x']=o['x']-o['x'].mean(); o['sg']=o['sg']-o['sg'].mean(); o['pct']=np.argsort(np.argsort(o['x']))/(len(A)-1)
            o['hascut']=np.full(len(A),not nocut)
            r=np.argsort(np.argsort(np.where(np.isnan(o['dist']),-999,o['dist']))); ok=~np.isnan(o['dist']); g=np.full(len(A),np.nan)
            if ok.sum()>20: g[ok]=np.argsort(np.argsort(o['dist'][ok]))/(ok.sum()-1)
            o['dpct']=g; out.append(o)
    print('events used',len(out),'golfer-events',sum(len(o['x']) for o in out),'skipped',skipped)
    return {k:np.concatenate([o[k] for o in out]) for k in out[0]}
def est(d,v,m):                                             # mean with uncertainty that treats each event as one unit
    e=d['ev'][m].astype(int); v=v[m]; N=len(v); mu=v.mean(); s=np.bincount(e,weights=v-mu); return mu,1.645*np.sqrt((s**2).sum())/N
def main():
    d=build(); y=d['sg']; x=d['x'].copy()
    for lab,m in (('events with a cut',d['hascut']==1),('no-cut events',d['hascut']==0)):   # one number per event type turns Data Golf's chances into strokes
        a,q=d['x'][m],y[m]; b=(a@q)/(a@a); x[m]=b*a; s=np.bincount(d['ev'][m].astype(int),weights=a*(q-b*a)); print(f'{lab}: strokes per unit of Data Golf chance {b:.2f} +/-{1.645*np.sqrt((s**2).sum())/(a@a):.2f} (n {m.sum()})')
    d['res']=y-x; d['r20']=d['t20']-d['p20']; d['r10']=d['t10']-d['p10']; d['rc']=d['cut']-d['pc']
    h=d['hascut']==1; print('average error, all golfers: top20 %+.1f top10 %+.1f cut %+.1f points; columns below are relative to these'%(100*d['r20'].mean(),100*d['r10'].mean(),100*d['rc'][h].mean()))
    d['r20']-=d['r20'].mean(); d['r10']-=d['r10'].mean(); d['rc']-=d['rc'][h].mean()
    print('spread of misses over 2 rounds, actual',round(d['res'].std(),2),'pure luck at',SD,'=',round(SD/2**.5,2))
    G={'TIER':[('top 10%',d['pct']>=.9),('75-90',(d['pct']>=.75)&(d['pct']<.9)),('50-75',(d['pct']>=.5)&(d['pct']<.75)),('25-50',(d['pct']>=.25)&(d['pct']<.5)),('bottom 25%',d['pct']<.25)],
       'ROUNDS IN LAST 2 YEARS (4 tours)':[(l,(d['n']>=a)&(d['n']<c)) for l,a,c in (('0-20',0,21),('21-50',21,51),('51-100',51,101),('101-150',101,151),('151+',151,999))],
       'DRIVING DISTANCE (within field)':[(l,(d['dpct']>=a)&(d['dpct']<c)) for l,a,c in (('shortest 20%',0,.2),('20-40',.2,.4),('40-60',.4,.6),('60-80',.6,.8),('longest 20%',.8,1.01))]+[('unknown',np.isnan(d['dpct']))],
       'WEEKS SINCE LAST EVENT':[(l,(d['off']>=a)&(d['off']<c)) for l,a,c in (('played last week',-1,1.5),('1 week off',1.5,2.5),('2-3 off',2.5,4.5),('4-7 off',4.5,8.5),('8+ off',8.5,200))]+[('no record',np.isnan(d['off']))]}
    big=d['n']>50; G['LITTLE DATA, leaving out the bottom quarter of the field']=[(l,m&(d['pct']>=.25)) for l,m in G['ROUNDS IN LAST 2 YEARS (4 tours)']]; G['TIME OFF, golfers with 51+ rounds only']=[(l,m&big) for l,m in G['WEEKS SINCE LAST EVENT']]
    for g,L in G.items():
        print(f'\n{g}\n{"":18}{"n":>6} {"SG/rd vs DG":>15} {"spread":>7} {"top20 vs DG":>15} {"top10 vs DG":>15} {"cut vs DG":>15}  SG by year 20..24')
        for l,m in L:
            if m.sum()<100: print(l,int(m.sum()),'too few'); continue
            f=lambda v,mm,k=1:'%+.*f +/-%.*f'%(2 if k==1 else 1,est(d,v,mm)[0]*k,2 if k==1 else 1,est(d,v,mm)[1]*k)
            hc=m&(d['hascut']==1)
            print(f"{l:18}{int(m.sum()):6} {f(d['res'],m):>15} {d['res'][m].std():7.2f} {f(d['r20'],m,100):>15} {f(d['r10'],m,100):>15} {f(d['rc'],hc,100) if hc.sum()>100 else '-':>15}  "+' '.join(f"{d['res'][m&(d['yr']==q)].mean():+.2f}" for q in YEARS))
    print('\nHOW WELL IT SORTS INSIDE EACH TIER (rank correlation; "possible" = if Data Golf were exactly right and the rest luck)')
    rk=lambda a:np.argsort(np.argsort(a)); c=lambda a,b:np.corrcoef(rk(a),rk(b))[0,1]; E=[np.where(d['ev']==i)[0] for i in np.unique(d['ev'])]
    for l,m in [('whole field',d['pct']>=0)]+G['TIER']+[('middle half',(d['pct']>=.25)&(d['pct']<.75))]:
        a=[];p=[];w=[]
        for i in E:
            j=i[m[i]]
            if len(j)<8: continue
            a.append(c(x[j],y[j])); w.append(len(j)); p.append(np.mean([c(x[j],x[j]+rng.normal(0,SD/2**.5,len(j))) for _ in range(40)]))
        a,w=np.array(a),np.array(w); print(f'{l:14} actual {np.average(a,weights=w):.3f} +/-{1.645*a.std()/len(a)**.5:.3f}  possible {np.average(p,weights=w):.3f}')
if __name__=='__main__': main()
