"""Round 5: does matching golfer to course add to Data Golf's history-and-fit prediction? 2020-2024 only.
Agreed: (1) driving distance at long courses, (2) approach skill from the distances the course asks for, (3) driving accuracy where fairways are hard to hit, (4) past results at this course.
Course labels: earlier years at that course (length may use this year's card, known beforehand). Long/hard = top third of labelled events.
No source gives each course's approach distances, so length stands in: long third asks for 176+, short third for 50-150, middle third for 151-200."""
import io,json,gzip,csv,contextlib,importlib.util,numpy as np
from pathlib import Path
from datetime import date
P=Path(__file__).resolve().parents[1]; sp=importlib.util.spec_from_file_location('r3',P/'round3_upside/analyze.py'); R=importlib.util.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(R)
d=R.d; n=len(d['x']); CR={}; SG={}
for y in range(2017,2025):
    for e in json.load(gzip.open(R.A.H/f'rounds/pga_{y}.json.gz')).values():
        q=date.fromisoformat(e['event_completed']).toordinal()
        for s in e['scores']:
            for i in range(1,5):
                r=s.get(f'round_{i}')
                if r and r.get('sg_total') is not None:
                    SG.setdefault(s['dg_id'],[]).append((q,r['course_num'],r['sg_total']))
                    if i<3: CR.setdefault(q*100000+int(e['event_id']),set()).add(r['course_num']); CR.setdefault(('g',s['dg_id'],q),set()).add(r['course_num'])
SG={k:np.array(sorted(v),float) for k,v in SG.items()}
CT=json.load(open(P.parent/'datagolf/course_table_by_year.json'))
def lab(cs,y,fn,same=False):
    v=[]
    for c in cs:
        t=[r for r in CT.get(str(int(c)),[]) if int(r['tournament_year'])<y or (same and int(r['tournament_year'])==y)]
        if same: t=sorted(t,key=lambda r:int(r['tournament_year']))[-1:]
        q=[fn(r) for r in t if fn(r) is not None]
        if q: v.append(np.mean(q))
    return np.mean(v) if v else np.nan
BP={}; BK={'short':('50-100','101-150'),'mid':('151-175','176-200'),'long':('176-200','201+')}
for y in range(2019,2024):
    o=P.parent/f'betsperts/views/{y}_full_year'
    for r in csv.DictReader(open(o/'off_the_tee_PGA.csv',encoding='utf-8-sig')):
        if int(r['SL Rds'])>=30: BP.setdefault((y,R.nm(r['playerName'])),{}).update(dist=R.f(r['Dr Distance']),acc=R.f(r['Dr Accuracy %']))
    for r in csv.DictReader(open(o/'approach_scoring_opps_PGA.csv',encoding='utf-8-sig')):
        if int(r['SL Rds'])>=30: BP.setdefault((y,R.nm(r['playerName'])),{})['b']={b:(R.f(r[b+' Total Shots']),R.f(r[b+' Scoring Opps i15%'])) for b in ('50-100','101-150','151-175','176-200','201+')}
def raw(j,k): return BP.get((int(d['yr'][j])-1,R.NM.get(int(d['id'][j]))),{}).get(k)
z=lambda a:(a-np.nanmean(a))/np.nanstd(a)
L=np.full(len(R.idx),np.nan); W=L.copy()
for a,i in enumerate(R.idx):
    from collections import Counter
    c=Counter(x for j in i for x in CR.get(('g',int(d['id'][j]),d['end'][j]),())); cs=[k for k,v in c.items() if v>=len(i)*.2]; y=int(d['yr'][i[0]])
    L[a]=lab(cs,y,lambda r:r['yardage']/r['par'] if r.get('yardage') and r.get('par') else None,True); W[a]=lab(cs,y,lambda r:r.get('adj_driving_accuracy'))
lo,hi=np.nanquantile(L,[1/3,2/3]); wc=np.nanquantile(W,1/3); E=d['ev'].astype(int); ll,ww=L[E],W[E]
Z=np.full((n,7),np.nan)   # distance, accuracy, asked-for approach, other approach, course history, distance x long, accuracy x hard
for a,i in enumerate(R.idx):
    b=[raw(j,'b') for j in i]; Q={}
    for buck in ('50-100','101-150','151-175','176-200','201+'):
        v=np.array([q[buck][1] if q and q[buck][0]>=40 else np.nan for q in b]); Q[buck]=z(v) if (~np.isnan(v)).sum()>=20 else np.full(len(i),np.nan)
    if L[a]==L[a]:
        ask=BK['long'] if L[a]>=hi else BK['short'] if L[a]<=lo else BK['mid']; oth=[k for k in Q if k not in ask]
        with np.errstate(all='ignore'): Z[i,2]=z(np.mean([Q[k] for k in ask],0)); Z[i,3]=z(np.mean([Q[k] for k in oth],0))
    for c,k in ((0,'dist'),(1,'acc')):
        v=np.array([raw(j,k) if raw(j,k) is not None else np.nan for j in i],float)
        if (~np.isnan(v)).sum()>=20: Z[i,c]=z(v)
    h=np.full(len(i),np.nan)
    for m,j in enumerate(i):
        g=SG.get(int(d['id'][j])); cs=CR.get(('g',int(d['id'][j]),d['end'][j]),())
        if g is None: continue
        g=g[g[:,0]<d['end'][j]-3]; at=np.isin(g[:,1],list(cs))
        if at.sum()>=4 and (~at).sum()>=30: h[m]=(g[at,2].mean()-g[~at,2].mean())*at.sum()/(at.sum()+20)   # better here than elsewhere, trimmed when there are few rounds
    if (~np.isnan(h)).sum()>=20: Z[i,4]=z(h)
long=ll>=hi; hard=ww<=wc; Z[:,5]=np.where(np.isnan(ll),np.nan,Z[:,0]*long); Z[:,6]=np.where(np.isnan(ww),np.nan,Z[:,1]*hard); R.Z=Z
hc=d['hascut']==1; Y=[('strokes a round',d['sg'],d['p20'],2,None),('top 20 points',R.Y[1][1],d['p20'],1,None),('made cut points',R.Y[3][1],d['pc'],1,hc)]
s=lambda b,r,q,k,a=0:f'{b[a]:+.{k}f} [{r[0,a]:+.{k}f}, {r[1,a]:+.{k}f}]  '+' '.join(f'{v:+.{k}f}' for v in q[:,a])
if __name__=='__main__':
    print('events labelled for length',int((~np.isnan(L)).sum()),f'(long: {hi:.1f}+ yards per par, short: under {lo:.1f}), for fairways',int((~np.isnan(W)).sum()),f'(hard: under {wc:.3f} hit)'); print('golfer-events: distance',int((~np.isnan(Z[:,0])).sum()),'approach',int((~np.isnan(Z[:,2])).sum()),'course history',int((~np.isnan(Z[:,4])).sum()))
    for l,y,p,k,m in Y:
        m=np.ones(n,bool) if m is None else m; print('\n'+l+' per step; range; each year 2020..2024')
        for nme,c,x,on,ow in (('1 Distance',0,5,long,'long courses'),('3 Accuracy',1,6,hard,'hard fairways')):
            print(f'  {nme} at {ow:14}',s(*R.fit([c],y,p,m&on)[:3],k)); lb=~np.isnan(ll if c==0 else ww); print(f'  {nme} elsewhere        ',s(*R.fit([c],y,p,m&lb&~on)[:3],k)); f=R.fit([c,x],y,p,m); print(f'     extra from the match    ',s(*f[:3],k,1))
        print('  2 Approach, asked-for     ',s(*R.fit([2],y,p,m)[:3],k)); f=R.fit([2,3],y,p,m); print('    asked-for beside others ',s(*f[:3],k)); print('    other distances         ',s(*f[:3],k,1))
        for t,w in (('long',ll>=hi),('middle',(ll<hi)&(ll>lo)),('short',ll<=lo)): print(f'    asked-for, {t:7} courses',s(*R.fit([2],y,p,m&w)[:3],k))
        print('  4 Course history          ',s(*R.fit([4],y,p,m)[:3],k))
