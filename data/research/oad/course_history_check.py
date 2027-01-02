import sys; sys.path.insert(0,'/home/user/golf/data/research/score_v1'); import locked as L,numpy as np
R=L.run([2020,2021,2022,2023,2024]); rng=np.random.default_rng(0); par={}
for y in range(2020,2025):
    for e in L.rd(L.H/f'rounds/pga_{y}.json.gz').values(): par[y,e['event_name']]=np.mean([s[k]['score']-s[k]['course_par'] for s in e['scores'] for k in('round_1','round_2') if s.get(k) and s[k].get('score')])
Q=[]
for r in R:
    h=r['Z'][:,6]; d=r['sg']-r['x']; ok=~np.isnan(d); d=d-np.nanmean(d); g=~np.isnan(h)&ok
    if g.sum()<30 or (r['year'],r['event']) not in par: continue
    hh=h[g]; Q.append((par[r['year'],r['event']],np.polyfit(hh,d[g],1)[0],d[g&(h>=np.quantile(hh,2/3))].mean(),d[g&(h<=np.quantile(hh,1/3))].mean(),d[ok&np.isnan(h)].mean() if (ok&np.isnan(h)).sum()>4 else np.nan,np.corrcoef(hh,d[g])[0,1]))
Q=np.array(Q); m=np.median(Q[:,0]); ci=lambda v:(lambda v:(lambda b:f'{v.mean():+.3f} [{np.percentile(b,5):+.3f}, {np.percentile(b,95):+.3f}]')(v[rng.integers(0,len(v),(3000,len(v)))].mean(1)))(v[~np.isnan(v)])
print(len(Q),'events; strokes a round against the Data Golf number (which already holds a little course history)')
for n,k in (('all',np.ones(len(Q),bool)),('easier half',Q[:,0]<=m),('harder half',Q[:,0]>m),('hardest fifth',Q[:,0]>=np.quantile(Q[:,0],.8))): q=Q[k]; print(f'{n:14}{len(q):4} best third of history {ci(q[:,2])} | worst third {ci(q[:,3])} | no history {ci(q[:,4])} | correlation {q[:,5].mean():+.3f}')
