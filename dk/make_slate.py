"""Put one event on the DK board: Data Golf, JBB Score, Floor, Ceiling and tags from the weekly sheet, written to dk/slates/slates.js.
  python3 dk/make_slate.py --past 2026_493     a past event, as it looked beforehand, with its real DraftKings salaries and ownership (an example to play with)
  python3 dk/make_slate.py --live              this week's event (needs DATAGOLF_API_KEY); salaries and projections come from the files loaded on the page"""
import sys,json,re
from pathlib import Path
from datetime import date
R=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(R/'board')); import build_sheet as B
OUT=R/'dk/slates/slates.js'; PTS=(23.9017,51.9698,-128.9,308.3425,-220.8846)      # Data Golf odds -> average DraftKings points, fit on 2020 to 2024 cut events
if '--past' in sys.argv: key=sys.argv[sys.argv.index('--past')+1]; a=B.past(key)
elif '--live' in sys.argv: key=None; a=B.live()
else: sys.exit(__doc__)
rows,_=B.table(*a); end=date.fromordinal(a[2]); dk={}
if key:
    d=B.L.rd(B.L.H/f'dk/{key}.json.gz'); dk={p['dg_id']:p for p in d['dfs_points'] if p.get('salary')}
name2id={(lambda f,l:f'{l.strip()} {f.strip()}'.strip())(*(g['player_name'].split(',',1) if ',' in g['player_name'] else (g['player_name'],''))):g['dg_id'] for g in a[0]}
G=[]
for o in rows:
    p=dk.get(name2id.get(o['n']))
    if key and not p: continue
    pc,t20,t10=o['cut'],o['t20'],o['t10']; g=dict(n=o['n'],x=o['x'],jbb=o['jbb'],floor=o['floor'],ceil=o['ceil'],tags=o['tags'],why=o['why'],cut=round(pc,3),pts=round(PTS[0]+PTS[1]*pc+PTS[2]*t20+PTS[3]*t10+PTS[4]*t10*t10,1))
    if p: g.update(sal=p['salary'],own=round(p.get('ownership') or 0,4))
    G.append(g)
S=json.loads(re.sub(r'^window\.SLATES=|;\s*$','',OUT.read_text())) if OUT.exists() else []
s=dict(id=key or f"{end.year}_{re.sub('[^a-z0-9]+','_',a[1].lower()).strip('_')}",event=a[1],end=end.isoformat(),example=bool(key),golfers=G); S=[x for x in S if x['id']!=s['id']]+[s]; S.sort(key=lambda x:x['end'],reverse=True)
OUT.parent.mkdir(exist_ok=True); OUT.write_text('window.SLATES='+json.dumps(S,separators=(',',':'),ensure_ascii=False)+';\n'); print(s['event'],s['end'],len(G),'golfers ->',OUT.relative_to(R))
