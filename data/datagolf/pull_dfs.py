"""Pull DraftKings points, salaries and ownership for past PGA Tour events (Data Golf). Skips files already there."""
from concurrent.futures import ThreadPoolExecutor
from pull_history import get,save,O
def job(e):
    n=f"dk/{e['calendar_year']}_{e['event_id']}.json.gz"
    if (O/n).exists(): return
    d=get('historical-dfs-data/points',tour='pga',site='draftkings',event_id=e['event_id'],year=e['calendar_year'])
    if d.get('dfs_points'): save(n,d)
    else: print('MISSING',n,str(d)[:120],flush=True)
if __name__=='__main__':
    L=get('historical-dfs-data/event-list'); E=[e for e in L if e['tour']=='pga' and e['dk_salaries']=='yes' and e['calendar_year']>=2020]; print(len(E),'events',min(e['calendar_year'] for e in L if e['tour']=='pga' and e['dk_salaries']=='yes'),'first year with salaries',flush=True)
    with ThreadPoolExecutor(5) as p: list(p.map(job,E))
    print('done',flush=True)
