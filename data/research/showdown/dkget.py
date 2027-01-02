"""Read DraftKings' public salary lists, slowly. Plain requests, no login."""
import json,time,subprocess,threading
lock=threading.Lock(); nxt=[0.]; GAP=.25
def get(u):
    with lock: w=nxt[0]-time.time(); nxt[0]=max(time.time(),nxt[0])+GAP
    if w>0: time.sleep(w)
    r=subprocess.run(['curl','-s','-m','20','-w','\n%{http_code}',u],capture_output=True,text=True).stdout.rsplit('\n',1); code=r[-1]
    if code in('403','429'): raise SystemExit(f'DraftKings said {code}: stopping')
    try: return json.loads(r[0]) if code=='200' else None
    except ValueError: return None
def meta(i):
    d=(get(f'https://api.draftkings.com/draftgroups/v1/{i}') or {}).get('draftGroup')
    if not d: return None
    c=d['contestType']; return dict(id=i,sport=c.get('sport'),type=c.get('contestTypeId'),game=c.get('gameType'),start=d.get('minStartTime','')[:16],suffix=d.get('startTimeSuffix') or '')
def players(i): return [(p['displayName'],p['draftableId'],p.get('salary')) for p in (get(f'https://api.draftkings.com/draftgroups/v1/draftgroups/{i}/draftables') or {}).get('draftables',[])]
