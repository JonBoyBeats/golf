"""How much does a golfer's Data Golf number for an event months away differ from today's? 2022 to 2024. Gaps between golfers, strokes a round."""
import sys,numpy as np; from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'score_v1')); import locked as L
R=sorted(L.run([2022,2023,2024]),key=lambda r:r['end'])
for lo,hi,nm in((5,9,'1 week'),(25,35,'1 month'),(80,100,'3 months'),(170,190,'6 months')):
    D=[];C=[];T=[];hit=[]
    for a,r in enumerate(R):
        for q in R[a+1:]:
            if not lo<=q['end']-r['end']<=hi: continue
            A=dict(zip(map(int,r['ids']),r['x'])); B=dict(zip(map(int,q['ids']),q['x'])); g=[i for i in A if i in B]
            if len(g)<30: continue
            u=np.array([A[i] for i in g]);v=np.array([B[i] for i in g]); D.append(np.std((v-v.mean())-(u-u.mean()))); C.append(np.corrcoef(u,v)[0,1]); t=np.argsort(-u)[:10]; hit.append(len(set(t)&set(np.argsort(-v)[:10])))
    print(f'{nm:9} {len(D):4} event pairs | correlation {np.mean(C):.2f} | typical change {np.mean(D):.2f} strokes | of today\'s top 10 there, still top 10: {np.mean(hit):.1f}')
