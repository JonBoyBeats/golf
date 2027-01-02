"""Numbers for the One and Done page: every 2027 event, who is likely to play, and our estimate of his chances and money there.
  python3 oad/make_board.py           writes oad/board_data.js (needs DATAGOLF_API_KEY)
  python3 oad/make_board.py --test 2026_2 FILE   the same with a past American Express standing in for this week's live odds
  python3 oad/make_board.py --check   our sim against Data Golf's own 2026 top 10 odds
Once Data Golf posts odds for the next event it gets their win, top 5, top 10 and cut chances, the real field, and JBB Score, Floor and Ceiling.
Every other event is our estimate from Data Golf ratings, last year's fields and 2026 payouts."""
import csv,gzip,json,os,sys,urllib.request,numpy as np; from pathlib import Path; from datetime import date,datetime,timezone; from collections import defaultdict
HERE=Path(__file__).resolve().parent; sys.path.insert(0,str(HERE.parent/'data/research/score_v1')); import locked as L
RSD=2.75                                                        # one round's swing around a golfer's number, strokes
BLOCK={'Hatton, Tyrrell'}; short={'The American Express':'AmEx','The Sentry':'Sentry','AT&T Pebble Beach Pro-Am':'Pebble','WM Phoenix Open':'Phoenix','The Genesis Invitational':'Genesis','Cognizant Classic':'Cognizant','Cadillac Championship':'Cadillac','THE PLAYERS Championship':'Players','Arnold Palmer Invitational':'Palmer',"Texas Children's Houston Open":'Houston','Valero Texas Open':'Valero','Masters Tournament':'Masters','RBC Heritage':'Heritage','THE CJ CUP Byron Nelson':'CJ Cup','Valspar Championship':'Valspar','Truist Championship':'Truist','PGA Championship':'PGA','Charles Schwab Challenge':'Schwab','The Memorial Tournament':'Memorial','RBC Canadian Open':'Canadian','U.S. Open':'U.S. Open','Travelers Championship':'Travelers','John Deere Classic':'John Deere','Genesis Scottish Open':'Scottish','The Open Championship':'The Open','3M Open':'3M','Sompo Championship':'Sompo','GO by Raymond James':'Raymond James','FedEx St. Jude Championship':'St. Jude','BMW Championship':'BMW'}
OUT=Path(sys.argv[sys.argv.index('--test')+2]) if '--test' in sys.argv else HERE/'board_data.js'; KEY={'Genesis','Players','Palmer','Masters','Memorial','St. Jude','BMW'}; MAJ26={'Masters':4.5,'PGA':3.69,'U.S. Open':4.5,'The Open':3.2}
PLAY={'regular':((.62,.55,.72,.72,.61,.46),(.09,.19,.28,.40,.38,.35)),'signature':((.93,.87,.76,.49,.41,.19),(.85,.80,.48,.28,.09,.01)),'major':((1,.88,.75,.58,.33,.12),(1,.94,.58,.36,.13,.05)),'playoff':((1,.94,.57,.47,.33,0),(1,.94,.46,.32,.02,0)),'BMW':((.95,.68,.43,.33,0,0),(.95,.68,.38,.18,0,0))}; PLAY['players']=PLAY['major']   # how often he played in 2026 by rank (1-20, 21-40, 41-60, 61-100, 101-160, lower), if he did / did not play it the year before (data/research/oad/field_guess.py)
def curves():                                                  # share of first prize by finish, from 2026 results
    d=json.load(gzip.open(HERE/'history/rickrungood_2026.json.gz','rt')); P=defaultdict(lambda:defaultdict(list)); SIG=('Pebble','Genesis Inv','Arnold','Heritage','Miami','Truist','Memorial','Travelers'); out={}
    for dt,nm,mo,pos in d['ev']:
        k='major' if any(x in nm for x in('Masters','PGA Champ','U.S. Open','The Open')) else 'playoff' if 'St. Jude' in nm or 'BMW' in nm else 'players' if 'Players' in nm else 'signature' if any(x in nm for x in SIG) else 'regular'; w=[mo[g] for g in pos if pos[g]==1]; f=w[0] if w else 4e6
        for g,p in pos.items():
            if 1<=p<=75 and mo[g]>0: P[k][p].append(mo[g]/f); P['all'][p].append(mo[g]/f)
    for k in P:
        x=sorted(P[k]); y=np.log([np.median(P[k][p]) for p in x]); v=np.exp(np.interp(np.arange(1,76),x,y)); out[k]=np.minimum.accumulate(v)
    return out
def sim(sg,pr,N,cut,sd,first,curve,rng,S=4000):               # chances and money if he plays, over S fields drawn by who is likely to play
    n=len(sg); inn=rng.random((S,n))<pr; sk=sg+rng.normal(0,sd,(S,n)) if sd else np.broadcast_to(sg,(S,n)); a=-2*sk+rng.normal(0,RSD*2**.5,(S,n)); a[~inn]=1e6; b=a-2*sk+rng.normal(0,RSD*2**.5,(S,n))
    if cut: mc=np.argsort(np.argsort(a,1),1)>=cut; b[mc]=1e6
    b[~inn]=1e6; r=np.argsort(np.argsort(b,1),1); ok=b<1e5; pay=np.r_[curve,np.zeros(max(0,n-75))][r]*ok*first; c=np.maximum(1,inn.sum(0)); f=lambda m:(m&ok).sum(0)/c
    return dict(win=f(r<1),t5=f(r<5),t10=f(r<10),cut=f(r<1e9),ev=pay.sum(0)/c)
def live_event():                                             # the next event's Data Golf odds and our sheet's scores, or None if they are not up
    sys.path.insert(0,str(HERE.parent/'board')); import build_sheet as B
    try: a=B.past(sys.argv[sys.argv.index('--test')+1]) if '--test' in sys.argv else B.live()
    except SystemExit as x: print(x); return None
    rows,rr=B.table(*a); by={o['n']:o for o in rows}; nmv=lambda g:(lambda f,l:f'{l.strip()} {f.strip()}'.strip())(*(g['player_name'].split(',',1) if ',' in g['player_name'] else (g['player_name'],''))); return a[0],a[1],a[2],[by[nmv(g)] for g in a[0]],rr['x'],np.mean([g['make_cut'] for g in a[0]])<.97
def check():
    rng=np.random.default_rng(0); C=curves(); A=[];B=[]
    for r in L.run([2026]):
        n=len(r['x'])
        if n<60: continue
        o=sim(r['x'],np.ones(n),n,65 if r['hascut'] else 0,0,1,C['all'],rng,3000); t=np.argsort(-r['x'])[:15]; A+=list(o['t10'][t]); B+=list(np.asarray(r['p10'])[t])
    A=np.array(A);B=np.array(B); print('top 15 golfers an event: our top 10 chance',A.mean().round(3),'Data Golf',B.mean().round(3),'| average miss',np.abs(A-B).mean().round(3),'| best-rated quarter',A[B>np.quantile(B,.75)].mean().round(3),B[B>np.quantile(B,.75)].mean().round(3))
def main():
    K=os.environ['DATAGOLF_API_KEY']; g=lambda p:json.load(urllib.request.urlopen('https://feeds.datagolf.com/'+p+'&file_format=json&key='+K,timeout=60))
    R=g('preds/get-dg-rankings?x=1')['rankings']; sched={e['event_id']:e for e in map(lambda e:{**e,'event_id':str(e['event_id'])},g('get-schedule?tour=pga&season=2027')['schedule'])}; C=curves(); rng=np.random.default_rng(1)
    past={str(e['event_id']):{s['dg_id'] for s in e['scores']} for e in L.rd(L.H/'rounds/pga_2026.json.gz').values() if e.get('scores')}; past['559']=past['524']      # Sompo takes the Rocket Classic's week
    sg=np.array([p['dg_skill_estimate'] for p in R]); ids=[p['dg_id'] for p in R]; rk=np.arange(len(R)); now=live_event(); shut=np.array([p['primary_tour']=='LIV' or p['player_name'] in BLOCK for p in R]); pros=np.array([not p['am'] for p in R])
    today=date.today(); EV=[]; cols=[]; score={}; names={p['dg_id']:p['player_name'] for p in R}
    for r in csv.DictReader((HERE/'purses_2027.csv').open()):
        if r['type'] in('alternate','team','fall') or r['event']=='Tour Championship': continue
        s=short[r['event']]; e=min((x for x in sched.values() if x['start_date']==r['start']),key=lambda x:-len(set(x['event_name'].lower().split())&set(r['event'].lower().split()))); ty=r['type']; old=np.array([i in past[e['event_id']] for i in ids]); N=len(past[e['event_id']])
        grp=np.searchsorted([20,40,60,100,160],rk,side='right'); t=np.array(PLAY['BMW' if s=='BMW' else ty]); p=np.where(old,t[0][grp],t[1][grp]); p=np.where(shut,np.where(old,.9,.05) if ty=='major' else 0,p)*pros; low=rk>=60; room=max(3,N-p[~low].sum())
        for _ in range(8): p[low]=np.minimum(.9,p[low]*room/max(1e-9,p[low].sum()))
        mo=max(0,(date.fromisoformat(r['start'])-today).days/30); sd=.23+.25*min(1,mo/6)**.7; first=(float(r['est_first_m']) if r['est_first_m'] else MAJ26[s])*1e6; host=s in('Genesis','Palmer','Memorial')
        on=now is not None and not any(e.get('live') for e in EV) and L.nm(now[1]) in (L.nm(e['event_name']),L.nm(r['event']))
        if on:                                                   # this week: their odds, the real field, our sheet's scores
            q,_,_,rows,x,hascut=now; at={d:i for i,d in enumerate(ids)}; w=sim(x,np.ones(len(q)),len(q),65 if hascut else 0,0,first,C[ty],rng,8000); o={k:np.zeros(len(ids)) for k in('win','t5','t10','cut','ev')}; p=np.zeros(len(ids)); miss=0
            for i,d in enumerate(q):
                if d['dg_id'] not in at: miss+=1; continue
                j=at[d['dg_id']]; p[j]=1; o['win'][j],o['t5'][j],o['t10'][j],o['cut'][j],o['ev'][j]=d['win'],d['top_5'],d['top_10'],d['make_cut'],w['ev'][i]; m=rows[i]; score[d['dg_id']]=[m['jbb'],m['floor'],m['ceil']]
            print('live odds for',r['event'],len(q),'golfers,',miss,'outside Data Golf\'s top 500 left out'); EV.append(dict(id=s,name=r['event'],date=r['start'],course=e['course'].split(';')[0],first=round(first/1e6,2),est=not r['est_first_m'],type=ty,key=s in KEY,field=len(q),live=True)); cols.append((p,o)); continue
        o=sim(sg,p,N,0 if ty=='playoff' or (ty=='signature' and not host) else 50 if host else 65,sd,first,C[ty],rng); EV.append(dict(id=s,name=r['event'],date=r['start'],course=e['course'].split(';')[0],first=round(first/1e6,2),est=not r['est_first_m'],type=ty,key=s in KEY,field=N)); cols.append((p,o))
    keep=[i for i in range(len(R)) if max(c[0][i] for c in cols)>=.25 or i<120]
    pl=[dict(id=ids[i],n=' '.join(reversed(R[i]['player_name'].split(', '))),sg=round(float(sg[i]),2),out=bool(shut[i]),s=score.get(ids[i]),e=[[round(float(p[i]),2)]+[round(float(o[k][i]),3) for k in('win','t5','t10','cut')]+[int(round(o['ev'][i]/1000))] if p[i]>=.05 else 0 for p,o in cols]) for i in keep]
    OUT.write_text('window.OAD='+json.dumps(dict(made=datetime.now(timezone.utc).strftime('%Y-%m-%d'),ev=EV,pl=pl),separators=(',',':'))+';\n'); print(len(EV),'events',len(pl),'golfers')
    for nm in('Scottie Scheffler','Rory McIlroy','Sam Burns','Min Woo Lee','Jon Rahm'): x=next(p for p in pl if p['n']==nm); print(nm,x['sg'],x['s'],{EV[j]['id']:(q[0],q[1],q[5]) for j,q in enumerate(x['e']) if q})
    print({e['id']:round(sum(c[0])) for e,c in zip(EV,cols)})
check() if '--check' in sys.argv else main()
