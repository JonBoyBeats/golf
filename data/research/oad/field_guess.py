"""Can we guess who plays each 2026 event well ahead, from last year's field and how good he is? Top 60 PGA regulars by latest Data Golf number, known 8+ weeks before."""
import sys,json,gzip,numpy as np; from pathlib import Path; from collections import defaultdict
R0=Path(__file__).resolve().parents[3]; sys.path.insert(0,str(R0/'data/research/score_v1')); import locked as L
SIG=('Pebble','Genesis Inv','Arnold','Heritage','Truist','Memorial','Travelers','Miami','Cadillac'); MAJ=('Masters','U.S. Open','PGA Champ','Open Championship','Players'); PO=('St. Jude','BMW')
K=lambda s:'playoff' if any(k in s for k in PO) else 'major/Players' if any(k in s for k in MAJ) and 'Houston' not in s else 'signature' if any(k in s for k in SIG) else 'regular'
Y={y:L.rd(L.H/f'rounds/pga_{y}.json.gz') for y in (2024,2025,2026)}
F={y:{str(e['event_id']):({s['dg_id'] for s in e['scores']},e['event_name'],L.D(e['event_completed'])) for e in Y[y].values() if e.get('scores')} for y in Y}
R=sorted(L.run([2025,2026]),key=lambda r:r['end'])
T=defaultdict(list); B=defaultdict(list)
for i,(f,nm,end) in F[2026].items():
    if i not in F[2025] or len(f)<40: continue
    Z=[r for r in R if end-420<r['end']<end-56]; W=[(int(a),e,b,r['end']) for e,r in enumerate(Z) for a,b in zip(r['ids'],r['x'])]   # numbers are against each field, so solve golfer + field strength together
    ids=sorted({w[0] for w in W}); gi={g:k for k,g in enumerate(ids)}; A=np.array([gi[w[0]] for w in W]); E=np.array([w[1] for w in W]); X=np.array([w[2] for w in W]); wt=.5**((end-np.array([w[3] for w in W]))/120); g_=np.zeros(len(ids)); e_=np.zeros(len(Z)); c=np.bincount(A); big=c>=8
    for _ in range(60): e_=np.bincount(E,(X-g_[A])*big[A],len(Z))/np.maximum(1,np.bincount(E,big[A],len(Z))); g_=np.bincount(A,wt*(X-e_[E]),len(ids))/np.bincount(A,wt)
    G=[ids[k] for k in np.argsort(-g_) if big[k]][:60]
    if nm.startswith('Masters'): N={s['dg_id']:s['player_name'] for e in Y[2026].values() for s in e['scores']}; print('check, top 12 before the Masters:',[N.get(g,g) for g in G[:12]])
    if len(G)<60: continue
    for a,g in enumerate([ids[k] for k in np.argsort(-g_) if big[k]][:250]): B[K(nm) if 'BMW' not in nm else 'BMW',int(np.searchsorted([20,40,60,100,160],a,side='right')),g in F[2025][i][0]].append(g in f)
    old=F[2025][i][0]; old2=F[2024].get(i,(set(),))[0]
    for a,g in enumerate(G): T[K(nm)].append((g in f,g in old,g in old2,a<20))
for k,v in T.items():
    v=np.array(v); p=lambda m:f'{v[m,0].mean():.0%} (n={m.sum()})' if m.sum() else '-'
    print(f'{k:14} {len(v)//60} events | played {v[:,0].mean():.0%} of the time | if played last year {p(v[:,1]==1)} | not last year {p(v[:,1]==0)} | both of last two {p((v[:,1]==1)&(v[:,2]==1))} | neither {p((v[:,1]==0)&(v[:,2]==0))} | top 20 golfers {p(v[:,3]==1)}')
print('\nby rank group, share who played: if he played it last year | if not')
for k in ('regular','signature','major/Players','playoff','BMW'): print(f'{k:14}',' '.join(f"{lab}: {np.mean(B[k,b,True]) if B[k,b,True] else float('nan'):.2f} ({len(B[k,b,True])}) | {np.mean(B[k,b,False]) if B[k,b,False] else float('nan'):.2f} ({len(B[k,b,False])})  " for b,lab in enumerate(('1-20','21-40','41-60','61-100','101-160','161+'))))
