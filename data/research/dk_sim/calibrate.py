"""Does the golfer simulation look like real golf? And how swingy is golf next to college basketball and the NBA?"""
import sim as S,numpy as np,csv,glob
O=S.load(); S.proj(O); rng=np.random.default_rng(1); print(len(O),'full-field cut events with ownership'); al=lambda k:np.concatenate([o[k] for o in O])
T=[S.points(o,400,rng) for o in O]; m=np.concatenate([t[0].mean(0) for t in T]); s=np.concatenate([t[0].std(0) for t in T]); c=np.concatenate([t[1].mean(0) for t in T]); pts=al('pts'); cut=al('cut')
print('average points: real %.1f sim %.1f | spread of one golfer around his average: real %.1f sim %.1f'%(pts.mean(),m.mean(),(pts-al('proj')).std(),np.sqrt((s**2).mean())))
print('made cut: points real %.1f sim %.1f; missed real %.1f sim %.1f; scoring points made-cut spread real %.1f'%(pts[cut].mean(),np.concatenate([t[0][t[1]] for t in T]).mean(),pts[~cut].mean(),np.concatenate([t[0][~t[1]] for t in T]).mean(),al('hole')[cut].std()))
q=np.digitize(al('pc'),np.quantile(al('pc'),np.arange(.1,1,.1)))
print('by Data Golf cut odds, tenths: cut real/sim, points real/sim'); print('  '+' | '.join(f'{cut[q==i].mean():.2f}/{c[q==i].mean():.2f} {pts[q==i].mean():.0f}/{m[q==i].mean():.0f}' for i in range(10)))
for p in (90,110,120): print(f'chance of {p}+ points: real {(pts>=p).mean():.3f} sim {np.mean([(t[0]>=p).mean() for t in T]):.3f}')
pr=al('proj'); ow=al('own')
def cv(p,a,w,l): r=(a-p*np.average(a,weights=w)/np.average(p,weights=w)); print(f'  {l:34} miss {np.sqrt(np.average(r**2,weights=w)):.1f} on an average of {np.average(a,weights=w):.1f} = {100*np.sqrt(np.average(r**2,weights=w))/np.average(a,weights=w):.0f}%')
print('\nHOW SWINGY: one player, weighted by how often the public plays him'); cv(pr,pts,ow,'Golf')
for l,g in (('College basketball','/home/user/jonboybeats/br_rankings/analysis/cbb/dk/2026-1*_*.csv'),('NBA','/home/user/jonboybeats/br_rankings/analysis/nba/dk/2026-1*_*.csv')):
    P=[];A=[];W=[]
    for f in glob.glob(g):
        for r in csv.DictReader(open(f,encoding='utf-8-sig')):
            try: p,a,w=float(r.get('fp') or r['fp_dk']),float(r['actual_dk']),float(r.get('field_own') or r.get('own') or 0)
            except (KeyError,ValueError,TypeError): continue
            if p>5 and w>0: P.append(p);A.append(a);W.append(w)
    if P: cv(np.array(P),np.array(A),np.array(W),f'{l} ({len(P)} player-games)')
    else: print('  ',l,'no usable rows',next(csv.reader(open(glob.glob(g)[0])))[:30] if glob.glob(g) else '')
