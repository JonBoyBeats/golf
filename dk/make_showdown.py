"""Put one showdown round on the DK board as its own slate in the dropdown.
  python3 dk/make_showdown.py --live ROUND                        this week's event, from what data/showdown/save.py stored, plus live strokes gained
  python3 dk/make_showdown.py --past "Event name" YEAR ROUND      an old round with its real prices, as it looked that morning (an example)"""
import sys,json,re; from pathlib import Path; import numpy as np
R=Path(__file__).resolve().parents[1]; sys.path[:0]=[str(R/'data/research/score_v1'),str(R/'data/research/showdown')]; import locked as L
OUT=R/'dk/slates/slates.js'; BASE,SLOPE=33.,3.7      # showdown points for an average golfer, and per stroke of Data Golf's number
ini=lambda s:' '.join(reversed([p.strip() for p in s.split(',',1)])) if ',' in s else s
def strokes(pc,t20): v=(L.STROKES_CUT,pc) if min(pc)<=.999 else (L.STROKES_NOCUT,t20); x=v[0]*np.array([L.ND.inv_cdf(min(.998,max(.002,p))) for p in v[1]]); return x-x.mean()
def write(ident,event,end,k,G,example):
    w=[g['wk'] for g in G if g.get('wk') is not None]; m=np.mean(w) if w else 0; [g.__setitem__('wk',round(g['wk']-m,2)) for g in G if g.get('wk') is not None]; mx=np.mean([g['x'] for g in G]); [g.update(x=round(g['x']-mx,2),pts=round(BASE+SLOPE*(g['x']-mx),1)) for g in G]
    S=json.loads(re.sub(r'^window\.SLATES=|;\s*$','',OUT.read_text())); S=[x for x in S if x['id']!=ident]+[dict(id=ident,event=f'{event} · Round {k} showdown',end=end,example=example,kind='showdown',round=k,golfers=sorted(G,key=lambda g:-g['x']))]; S.sort(key=lambda x:(x['end'],x.get('round',0)),reverse=True); OUT.write_text('window.SLATES='+json.dumps(S,separators=(',',':'),ensure_ascii=False)+';\n'); print(ident,len(G),'golfers')
def past(name,y,k):
    import prices as P; e,pr=[z for z in P.link() if z[0]['year']==y and name.lower() in z[0]['event'].lower()][0]; raw=[v for v in L.rd(L.H/f'rounds/pga_{y}.json.gz').values() if v['event_name']==e['event']][0]; sc={s['dg_id']:s for s in raw['scores']}; D={j:{int(r[1]):r for r in e['rows'][e['rows'][:,0]==j]} for j in range(1,k+1)}; G=[]; tot={g:sum(D[j][g][4] for j in range(1,k)) for g in D[1] if all(g in D[j] for j in range(1,k))}; rank=sorted(tot.values())
    tee={g:D[k][g][11] for g in pr[k] if g in D[k]}; mid=np.nanmedian(list(tee.values()))
    for g,s in pr[k].items():
        if g not in tot or g not in D[k]: continue
        p=rank.index(tot[g])+1; G.append(dict(n=ini(sc[g]['player_name']),sal=s,x=float(D[1][g][2]),wk=float(np.mean([D[j][g][6] for j in range(1,k)])-D[1][g][2]),drv=None if np.isnan(D[1][g][7]) else round(float(np.mean([D[j][g][7] for j in range(1,k)])),2),pos=('T' if rank.count(tot[g])>1 else '')+str(p),tee=sc[g][f'round_{k}'].get('teetime') or '',early=bool(tee[g]<=mid)))
    write(f"sd_{y}_{re.sub('[^a-z0-9]+','_',e['event'].lower()).strip('_')}_r{k}",e['event'],L.date.fromordinal(e['end']).isoformat(),k,G,True)
def live(k):
    sys.path.insert(0,str(R/'data/datagolf')); import pull_history as H
    from prices import nm
    base=sorted(d for d in (R/'data/showdown').glob('20*') if d.is_dir())[-1]; last=lambda p:json.loads(sorted(base.glob(p))[-1].read_text()); odds=last('pre_*_odds.json')['baseline']; dk=last(f'r{k}/*_dk.json'); dgf=sorted(base.glob(f'r{k}/*_dg.json')); info={nm(ini(q['player_name'])):q for q in (json.loads(dgf[-1].read_text())['projections'] if dgf else [])}
    odds=[o for o in odds if o.get('top_20') is not None]; x=dict(zip([nm(ini(o['player_name'])) for o in odds],strokes([o['make_cut'] for o in odds],[o['top_20'] for o in odds]))); so=[H.get('preds/live-tournament-stats',stats='sg_total,sg_ott',round=str(j),display='value',tour='pga') for j in range(1,k)]
    for d in so:
        if re.sub('[^a-z0-9]+','_',d['event_name'].lower()).strip('_') not in base.name: sys.exit(f"Data Golf's live stats are for {d['event_name']}, not this event")
    sg=[{nm(ini(q['player_name'])):q for q in d['live_stats'] if q.get('thru')==18 and q.get('sg_total') is not None} for d in so]; G=[]; miss=[]
    for n,ident,s in dk['players']:
        q=nm(n); i=info.get(q,{})
        if q not in x: miss.append(n); continue
        if not all(q in d for d in sg): continue
        t=i.get('teetime') or ''; G.append(dict(n=n,cell=f'{n} ({ident})',sal=s,x=float(x[q]),wk=float(np.mean([d[q]['sg_total'] for d in sg])-x[q]) if sg else None,drv=round(float(np.mean([d[q]['sg_ott'] for d in sg])),2) if sg and all(d[q].get('sg_ott') is not None for d in sg) else None,pos=(i.get('position') or '').split(' ')[0],tee=t,early=None if not i else bool(i.get('morning_wave'))))
    print('no Data Golf number for:',miss[:10]); write(f"sd_{base.name}_r{k}",json.loads(sorted(base.glob('pre_*_odds.json'))[-1].read_text())['event_name'],base.name[:10],k,G,False)
if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--live': live(int(sys.argv[2]))
    elif len(sys.argv)==5 and sys.argv[1]=='--past': past(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
    else: sys.exit(__doc__)
