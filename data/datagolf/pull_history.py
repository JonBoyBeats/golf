"""Pull Data Golf history into data/datagolf/history (gzipped JSON). Skips files already there. Needs DATAGOLF_API_KEY; never prints it."""
import os,json,gzip,time,threading,urllib.request,urllib.parse,urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
O=Path(__file__).parent/'history'; KEY=os.environ['DATAGOLF_API_KEY']; lock=threading.Lock(); nxt=[0.]
def get(path,**p):
    for a in range(4):
        with lock:                                  # start at most one call every 1.6s (limit is 45 a minute)
            w=nxt[0]-time.time(); nxt[0]=max(time.time(),nxt[0])+1.6
        if w>0: time.sleep(w)
        try:
            with urllib.request.urlopen('https://feeds.datagolf.com/'+path+'?'+urllib.parse.urlencode(dict(p,key=KEY,file_format='json')),timeout=120) as r: b=r.read().decode()
            try: return json.loads(b)
            except ValueError: return {'_err':b[:120].replace(KEY,'***')}
        except urllib.error.HTTPError as e:
            if e.code==429:
                with lock: nxt[0]=time.time()+310
                continue
            return {'_err':f'{e.code} '+e.read().decode()[:120].replace(KEY,'***')}
        except Exception as e: last=type(e).__name__
    return {'_err':'gave up'}
def save(name,d):
    f=O/name; f.parent.mkdir(parents=True,exist_ok=True)
    with open(f,'wb') as h, gzip.GzipFile(fileobj=h,mode='wb',mtime=0) as g: g.write(json.dumps(d,sort_keys=True,separators=(',',':')).encode())
def job(j):
    name,path,p=j
    if (O/name).exists(): return
    d=get(path,**p)
    if not d or '_err' in d or (path.startswith('preds') and not d.get('baseline')): print('MISSING',name,str(d)[:140],flush=True); return
    save(name,d)
if __name__=='__main__':
    E=get('historical-odds/event-list',tour='pga'); assert isinstance(E,list),E
    save('pred_event_list.json.gz',E)
    J=[(f'rounds/{t}_{y}.json.gz','historical-raw-data/rounds',dict(tour=t,event_id='all',year=y)) for y in range(2026,2016,-1) for t in ('pga','kft','euro','liv') if not(t=='liv' and y<2022)]
    J+=[(f"predictions/{e['calendar_year']}_{e['event_id']}.json.gz",'preds/pre-tournament-archive',dict(event_id=e['event_id'],year=e['calendar_year'],odds_format='percent')) for e in E if e['calendar_year']>=2020]
    print(len(J),'jobs',flush=True)
    with ThreadPoolExecutor(5) as p: list(p.map(job,J))
    print('done',len(list(O.glob('*/*.gz'))),'files',flush=True)
