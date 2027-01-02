"""Round slates with real prices and real round points, for worth.js. 2020 to 2024."""
from prices import *
import sys
out=[]
for e,P in link():
    R=e['rows']
    for k in (2,3,4):
        if k not in P: continue
        D={j:{int(r[1]):r for r in R[R[:,0]==j]} for j in range(1,k+1)}; G=[g for g in P[k] if all(g in D[j] for j in range(1,k+1))]
        if len(G)<50: continue
        x=np.array([D[1][g][2] for g in G]); s=np.array([np.mean([D[j][g][6] for j in range(1,k)]) for g in G]); s=s-s.mean()-(x-x.mean()); t=np.array([D[k][g][11] for g in G]); out.append(dict(year=e['year'],event=e['event'],round=k,x=x.round(3).tolist(),s=s.round(3).tolist(),sal=[P[k][g] for g in G],pts=[round(D[k][g][5],2) for g in G],early=(t<=np.nanmedian(t)).tolist()))
json.dump(out,open(sys.argv[1],'w')); print(len(out),'slates',{k:sum(o['round']==k for o in out) for k in(2,3,4)})
