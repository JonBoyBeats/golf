"""Save what the field sees before each showdown round, and what it did after. Nothing here runs by itself.
  python3 data/showdown/save.py before                      salaries, contests and payouts (DraftKings) plus Data Golf's showdown projections, stamped with the time
  python3 data/showdown/save.py add FILE SOURCE ROUND       a file you downloaded: SOURCE = bp, etr, dg or standings; ROUND = 1 to 4
Lands in data/showdown/<event>/r<round>/. Save before lock; standings after the round."""
import sys,json,re,shutil,subprocess; from pathlib import Path; from datetime import datetime,timezone
H=Path(__file__).resolve().parent; R=H.parents[1]; sys.path[:0]=[str(R/'data/research/showdown'),str(R/'data/datagolf')]; import dkget as K
slug=lambda s:re.sub('[^a-z0-9]+','_',s.lower()).strip('_'); now=lambda:datetime.now(timezone.utc).strftime('%Y%m%dT%H%MZ')
def put(p,d): p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(d,separators=(',',':'),ensure_ascii=False)); print('saved',p.relative_to(R))
def event():
    import pull_history as H2
    s=H2.get('get-schedule',tour='pga',upcoming_only='no')['schedule']; t=datetime.now(timezone.utc).date().isoformat(); near=[e for e in s if e['start_date']<=t]; nxt=[e for e in s if e['start_date']>t]
    e=max(near,key=lambda e:e['start_date']) if near else None; days=(datetime.fromisoformat(t)-datetime.fromisoformat(e['start_date'])).days if e else 99
    return (e if days<=4 else min(nxt,key=lambda e:e['start_date'])),H2
def before():
    e,H2=event(); gap=(datetime.fromisoformat(e['start_date'])-datetime.now(timezone.utc).replace(tzinfo=None)).total_seconds()/86400
    if gap>1.5: print('next event',e['event_name'],'starts',e['start_date'],'- nothing to save yet'); return
    base=H/f"{e['start_date']}_{slug(e['event_name'])}"; t=now(); print('event:',e['event_name'],e['start_date'])
    L=K.get('https://www.draftkings.com/lobby/getcontests?sport=GOLF') or {}; G={g['DraftGroupId']:g for g in L.get('DraftGroups') or []}; n=0
    for g in G:
        m=K.meta(g)
        if not m or m['type'] not in(84,85,86,87) or 'Late' in m['suffix']: continue
        C=[c for c in L['Contests'] if c['dg']==g]; C.sort(key=lambda c:-c['po']); pay=[]
        for c in C[:12]: d=(K.get(f"https://api.draftkings.com/contests/v1/contests/{c['id']}?format=json") or {}).get('contestDetail') or {}; pay.append(dict(id=c['id'],name=c['n'],fee=c['a'],entries=c['m'],max=c['mec'],payouts=[(x['minPosition'],x['maxPosition'],next(iter(x['tierPayoutDescriptions'].values()),'')) for x in d.get('payoutSummary',[])]))
        put(base/f"r{m['type']-83}/{t}_dk.json",dict(**m,players=[(a,str(b),s) for a,b,s in K.players(g)],contests=pay)); n+=1
    if not n: print('no showdown slates in the DraftKings lobby yet')
    d=H2.get('preds/fantasy-projection-defaults',tour='pga',site='draftkings',slate='showdown')
    if slug(d.get('event_name',''))==slug(e['event_name']): put(base/f"r{d['round_num']}/{t}_dg.json",d)
    else: print("Data Golf's showdown projections are still for",d.get('event_name'),'- not saved')
    if not list(base.glob('pre_*_odds.json')) and gap>-.4:      # the pre-tournament number everything is measured against; only saved before round 1
        o=H2.get('preds/pre-tournament',tour='pga',dead_heat='yes',odds_format='percent',add_position='10,20')
        if slug(o.get('event_name',''))==slug(e['event_name']): put(base/f'pre_{t}_odds.json',o)
    m=H2.get('preds/fantasy-projection-defaults',tour='pga',site='draftkings',slate='main')
    if slug(m.get('event_name',''))==slug(e['event_name']) and not list(base.glob('pre_*_dg_main.json')): put(base/f'pre_{t}_dg_main.json',m)
def add(f,src,r):
    if src not in('bp','etr','dg','standings') or r not in '1234': sys.exit(__doc__)
    e,_=event(); d=H/f"{e['start_date']}_{slug(e['event_name'])}/r{r}"; d.mkdir(parents=True,exist_ok=True); o=d/f"{now()}_{src}{Path(f).suffix.lower()}"; shutil.copyfile(f,o); print('saved',o.relative_to(R))
if __name__=='__main__':
    if sys.argv[1:]==['before']: before()
    elif len(sys.argv)==5 and sys.argv[1]=='add': add(*sys.argv[2:])
    else: sys.exit(__doc__)
