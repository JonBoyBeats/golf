"""JBB Score version 1. LOCKED 2026-12-31. Do not tune after 2025 and 2026 are opened; changes become version 2.
Run: python3 locked.py                 -> 2020-2024 (the years it was built on)
     python3 locked.py --open-holdout  -> 2025 and 2026, once, after Jon's go. Needs Betsperts 2024 and 2025 Off the Tee and Putting Ranges.
Everything for an event uses only rounds before it and Betsperts' previous calendar year. Standard scores are within that week's field."""
import sys,json,gzip,csv,importlib.util,numpy as np
from pathlib import Path
from datetime import date
from statistics import NormalDist
P=Path(__file__).resolve().parents[2]; H=P/'datagolf/history'; ND=NormalDist(); D=lambda s:date.fromisoformat(s).toordinal()
sp=importlib.util.spec_from_file_location('names',P/'research/dg_vs_experts/analyze.py'); _m=importlib.util.module_from_spec(sp); sp.loader.exec_module(_m); nm=_m.nm
# --- frozen settings ---
STROKES_CUT,STROKES_NOCUT=2.10,1.31      # turns Data Golf's odds into strokes a round (events with and without a cut)
NUDGE=0.032                              # strokes a round per point of the four pieces added up
LIKE,STRONG,DISLIKE=.8,.9,.2             # top fifth, top tenth, bottom fifth of the week's field
QUIET_RANK=30                            # score shows nothing for Data Golf's top 30, or at majors
SEEN_2026={'12','556','480','33','19'}   # the five 2026 events already looked at stay out of the check
MAJORS=('Masters','PGA Championship','U.S. Open','Open Championship')
rd=lambda f:json.load(gzip.open(f)); num=lambda s:float(s.replace(',','')) if s else np.nan
def z(v,least=20):
    o=np.full(len(v),np.nan); k=~np.isnan(v)
    if k.sum()>=least and v[k].std()>0: o[k]=(v[k]-v[k].mean())/v[k].std()
    return o
def top(v,q,least=20): k=~np.isnan(v); return (v>=np.quantile(v[k],q))&k if k.sum()>=least else np.zeros(len(v),bool)
def load(last):
    ev={};LAST={};G={};EV=[]
    for f in sorted((H/'rounds').glob('*.gz')):
        t,y=f.name.split('.')[0].split('_')
        if int(y)>last: continue
        for e in rd(f).values():
            if not isinstance(e,dict) or 'scores' not in e: continue
            q=D(e['event_completed'])
            for s in e['scores']:
                if s.get('round_1'): LAST.setdefault(s['dg_id'],[]).append(q)
            if t=='pga': ev[int(y),str(e['event_id'])]=e; EV.append((q,e))
    EV.sort(key=lambda t:t[0])
    for q,e in EV:                                         # field strength: walk forward, rate each field on what came before
        r=lambda g:(sum(k[4] for k in G.get(g,[])[-100:])-20)/(len(G.get(g,[])[-100:])+20); f=np.mean([r(s['dg_id']) for s in e['scores']]); new=[]
        for i in range(1,5):
            C={}
            for s in e['scores']:
                k=s.get(f'round_{i}')
                if k and k.get('sg_total') is not None: C.setdefault(k.get('course_num'),[]).append((s['dg_id'],k))
            for c,L in C.items():
                db=[k.get('doubles_or_worse') for _,k in L]; mu=np.mean([v for v in db if v is not None]) if len(L)>=10 and any(v is not None for v in db) else np.nan
                new+=[(g,(q,i,np.nan if k.get('sg_t2g') is None else k['sg_t2g'],k['sg_total'],k['sg_total']+f,c or 0,np.nan if v is None else v-mu)) for (g,k),v in zip(L,db)]
        for g,k in new: G.setdefault(g,[]).append(k)
    return ev,{g:np.array(sorted(v),float) for g,v in G.items()},{g:sorted(v) for g,v in LAST.items()}
def betsperts(y):
    B={}
    for v,c in (('off_the_tee',['Dr Distance']),('putting_ranges',['3-5 ft','5-10 ft'])):
        for r in csv.DictReader(open(P/f'betsperts/views/{y}_full_year/{v}_PGA.csv',encoding='utf-8-sig')):
            if int(r['SL Rds'])>=30: B.setdefault(nm(r['playerName']),{}).update({k:num(r[k]) for k in c})
    return B
def recipe(ids,names,pc,p20,event,end,courses,G,LAST,B):   # the whole model for one week's field
    n=len(ids); nocut=pc.min()>.999; x=np.array([ND.inv_cdf(min(max(p,.002),.998)) for p in (p20 if nocut else pc)])*(STROKES_NOCUT if nocut else STROKES_CUT); x-=x.mean(); rank=n-np.argsort(np.argsort(x,kind='stable'),kind='stable')
    F=np.full((n,7),np.nan); rest=np.zeros(n)              # t2g form, 3+, putt 3-5, putt 5-10, distance, doubles, course history
    for j,g in enumerate(ids):
        l=[q for q in LAST.get(g,[]) if q<end-3]; w=(end-3-l[-1])/7 if l else 99; rest[j]=1 if w<1.5 else -1 if 2.5<=w<8.5 else 0
        h=G.get(g); b=B.get(nm(names[j]),{}); F[j,2:5]=[b.get(k,np.nan) for k in ('3-5 ft','5-10 ft','Dr Distance')]
        if h is None: continue
        h=h[h[:,0]<end-3]; t=h[~np.isnan(h[:,2])][-50:]
        if len(t)==50 and t[-12,0]>=end-270: F[j,0]=t[-12:,2].mean()-t[:,2].mean(); F[j,1]=(t[-12:,4]>=3).mean()
        v=h[~np.isnan(h[:,6])][-50:]
        if len(v)==50 and v[-1,0]>end-365: F[j,5]=v[:,6].mean()
        at=np.isin(h[:,5],courses)
        if at.sum()>=4 and (~at).sum()>=30: F[j,6]=(h[at,3].mean()-h[~at,3].mean())*at.sum()/(at.sum()+20)
    Z=np.c_[tuple(z(F[:,c]) for c in range(7))]; short=z(Z[:,2]+Z[:,3]); o=np.nan_to_num; score=o(Z[:,0])+o(Z[:,1])+o(short)+rest; major=any(m in event for m in MAJORS); live=(rank>QUIET_RANK)&(not major)
    mid=(rank>n*.25)&(rank<=n*.75); tags={'Bomber':top(F[:,4],.8),'Volatile':top(F[:,5],.8),'Course history':top(F[:,6],.8)&mid}; q=np.argsort(np.argsort(score,kind='stable'),kind='stable')/(n-1); like=q>=LIKE
    floor=o(Z[:,0])+rest+o(short); ceil=o(Z[:,1])+o(Z[:,4])+o(Z[:,5])+o(short)
    return dict(x=x,rank=rank,nudge=NUDGE*(score-score.mean()),raw=score,like=like,arrow=np.where(~live,0,np.where(q>=STRONG,2,np.where(like,1,np.where(q<=DISLIKE,-1,0)))),live=live,tags=tags,anytag=tags['Bomber']|tags['Volatile']|tags['Course history'],floor=top(floor,.8),ceiling=top(ceil,.8),floorv=floor,ceilv=ceil,major=major,Z=Z,short=short,rest=rest,form=~np.isnan(F[:,0]))
def run(years):
    ev,G,LAST=load(max(years)); out=[]; BB={}
    for y in years:
        B=BB.setdefault(y,betsperts(y-1))
        for f in sorted((H/'predictions').glob(f'{y}_*.gz')):
            eid=f.name.split('.')[0].split('_')[1]; e=ev.get((y,eid)); p=rd(f)
            if e is None or not p.get('baseline_history_fit') or (y==2026 and eid in SEEN_2026): continue
            sc={s['dg_id']:s for s in e['scores']}; L=[q for q in p['baseline_history_fit'] if q.get('top_20') is not None and q['dg_id'] in sc and sc[q['dg_id']].get('round_1')]
            if len(L)<40 or not any(s.get('round_2') for s in e['scores']): continue   # small fields, and the cancelled 2020 Players
            cn=[sc[q['dg_id']][r]['course_num'] for q in L for r in ('round_1','round_2') if sc[q['dg_id']].get(r)]; cs=[c for c in set(cn) if cn.count(c)>=.1*len(cn)]; g=lambda k:np.array([q[k] for q in L],float)
            r=recipe([q['dg_id'] for q in L],[q['player_name'] for q in L],g('make_cut'),g('top_20'),e['event_name'],D(e['event_completed']),cs,G,LAST,B)
            pos={}; fin=[s['fin_text'].lstrip('T') for s in e['scores']]; [pos.__setitem__(int(t),pos.get(int(t),0)+1) for t in fin if t.isdigit()]
            sh=lambda s,c:(lambda t:min(1,max(0,c-int(t)+1)/pos[int(t)]) if t.isdigit() else 0.)(s['fin_text'].lstrip('T')); S=[sc[q['dg_id']] for q in L]; r3=np.mean([bool(s.get('round_3')) for s in S if s.get('round_2')]); cr='round_4' if r3>.8 else 'round_3'
            sg=np.array([np.mean([s['round_1']['sg_total'],s['round_2']['sg_total']]) if s.get('round_2') and s['round_1'].get('sg_total') is not None and s['round_2'].get('sg_total') is not None else np.nan for s in S],float)
            r.update(year=y,end=D(e['event_completed']),event=e['event_name'],ids=np.array([q['dg_id'] for q in L]),names=[q['player_name'] for q in L],sg=sg,hascut=g('make_cut').min()<=.999,p20=g('top_20'),p10=g('top_10'),pc=g('make_cut'),t20=np.array([sh(s,20) for s in S]),t10=np.array([sh(s,10) for s in S]),cut=np.array([bool(s.get(cr)) for s in S],float)); out.append(r)
    return out
def boot(T,f,B=2000):
    rng=np.random.default_rng(11); T=np.array(T,float); s=[f(T[rng.integers(0,len(T),len(T))]) for _ in range(B)]; return f(T),*np.percentile(s,[5,95]),np.std(s)
def pairs(O,who):
    W=[]
    for r in O:
        k=np.where(who(r)&~np.isnan(r['sg']))[0]; p,q=np.triu_indices(len(k),1); p,q=k[p],k[q]; da=r['nudge'][p]-r['nudge'][q]; m=(abs(r['x'][p]-r['x'][q])<.15)&(abs(da)>=.08); t=(r['sg'][p]-r['sg'][q])[m]*np.sign(da[m]); W.append(((t>0).sum()+.5*(t==0).sum(),m.sum()))
    return W
def extra(O,who,a,p,cutonly=False):
    U=[r for r in O if r['hascut'] or not cutonly]; av=np.concatenate([r[a]-r[p] for r in U]).mean(); return [((r[a]-r[p]-av)[who(r)].sum(),who(r).sum()) for r in U]
def report(O):
    ys=sorted({r['year'] for r in O}); pc=lambda T:100*T[:,0].sum()/max(T[:,1].sum(),1); lv=lambda r:r['live']
    def line(l,fn): W=fn(O); b=boot(W,pc); print(f'  {l:44}{b[0]:+6.1f} [{b[1]:+.1f}, {b[2]:+.1f}]  a week {np.array(W)[:,1].mean():5.0f}  by year '+' '.join(f'{pc(np.array(fn([r for r in O if r["year"]==q]),float)):+.1f}' for q in ys)); return b
    print(f'{len(O)} events, {sum(len(r["x"]) for r in O)} golfers, {sum(r["major"] for r in O)} majors, years {ys}'); print('THE TWO MEASURES'); 
    b1=line('1. close calls won, % (31+, no majors)',lambda o:pairs(o,lv)); b2=line('2. liked and tagged: extra top 20 points',lambda o:extra(o,lambda r:r['live']&r['like']&r['anytag'],'t20','p20'))
    print('FOR INFORMATION'); line('close calls, top 30 (score is quiet)',lambda o:pairs(o,lambda r:(r['rank']<=30)&(not r['major']))); line('close calls, majors (score is quiet)',lambda o:pairs([r for r in o if r['major']],lambda r:r['rank']>0) or [(0,1)])
    for l,w in (('strong like',lambda r:r['arrow']==2),('like',lambda r:r['arrow']==1),('dislike',lambda r:r['arrow']==-1),('liked, no tag',lambda r:r['live']&r['like']&~r['anytag'])): line(l+': extra top 20',lambda o,w=w:extra(o,w,'t20','p20')); line(l+': extra made cut',lambda o,w=w:extra(o,w,'cut','pc',True))
    for t in ('Bomber','Volatile','Course history'): line(f'liked + {t}: extra top 20',lambda o,t=t:extra(o,lambda r:r['live']&r['like']&r['tags'][t],'t20','p20'))
    for l,a in (('floor',lambda r:r['floor']&~r['ceiling']),('ceiling',lambda r:r['ceiling']&~r['floor']),('both',lambda r:r['floor']&r['ceiling'])): line(l+' read: extra made cut',lambda o,a=a:extra(o,a,'cut','pc',True)); line(l+' read: extra top 10',lambda o,a=a:extra(o,a,'t10','p10'))
    return b1,b2
if __name__=='__main__':
    hold='--open-holdout' in sys.argv
    if hold:                                               # opened once, on purpose: needs Jon's go typed out and all four files
        miss=[f'{y} {v}' for y in (2024,2025) for v in ('off_the_tee','putting_ranges') if not (P/f'betsperts/views/{y}_full_year/{v}_PGA.csv').exists()]
        if miss or '--jon-said-go' not in sys.argv: sys.exit(f'2025 and 2026 stay closed. Missing files: {miss}. Also needs --jon-said-go.')
    report(run([2025,2026] if hold else [2020,2021,2022,2023,2024]))
