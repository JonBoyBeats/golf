"""Do showdown prices move with this week's play? And what a price says on top of Data Golf. Uses whatever salary history is down so far, 2020 to 2024 events."""
import json,pickle,re,unicodedata,numpy as np,sys; from pathlib import Path; from datetime import datetime
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'score_v1')); import locked as L
nm=lambda s:re.sub('[^a-z]','',re.sub(r'\b(jr|sr|ii|iii|iv)\b','',unicodedata.normalize('NFKD',s.replace('ø','o')).encode('ascii','ignore').decode().lower()))
X=[e for e in pickle.load(open('/tmp/claude-0/s/081726653978/scratchpad/showdown.pkl','rb'))]; H=[json.loads(l) for l in (Path(__file__).resolve().parents[2]/'showdown/history/salaries.jsonl').open()]
names={}; 
for y in range(2020,2025):
    for k,e in L.rd(L.H/f'rounds/pga_{y}.json.gz').items():
        for s in e.get('scores',[]): a=s['player_name'].split(', '); names[s['dg_id']]=nm(a[1]+a[0]) if len(a)>1 else nm(a[0])
def link():                                                # event -> {round: {golfer: salary}}
    out=[]
    for e in X:
        P={}
        for h in H:
            d=datetime.fromisoformat(h['start'][:10]).toordinal()
            if e['end']-5<=d<=e['end']+1: m={nm(n):s for n,s in h['players'] if s}; ids={g:m[names[g]] for g in set(e['rows'][:,1].astype(int)) if names[g] in m}; 
            else: continue
            if len(ids)>.6*len(set(e['rows'][e['rows'][:,0]==h['round'],1])) and len(ids)>len(P.get(h['round'],{})): P[h['round']]=ids
        if len(P)>=3: out.append((e,P))
    return out
def est(Q):                                                # Q = list of (A, y): slopes with a 90% range, events resampled
    rng=np.random.default_rng(0); M=np.array([a.T@a for a,_ in Q]); V=np.array([a.T@y for a,y in Q]); b=np.linalg.solve(M.sum(0),V.sum(0)); I=rng.integers(0,len(Q),(500,len(Q))); Z=np.array([np.linalg.solve(M[i].sum(0),V[i].sum(0)) for i in I]); return b,np.percentile(Z,5,0),np.percentile(Z,95,0)
fmt=lambda r,d=2:'  '.join(f'{a:+.{d}f} [{b:+.{d}f}, {c:+.{d}f}]' for a,b,c in zip(*r))
if __name__=='__main__':
    Z=link(); print(len(Z),'events with prices for at least three rounds')
    for k in (2,3,4):
        A=[];B=[]
        for e,P in Z:
            R=e['rows']; 
            if k not in P: continue
            base=P.get(1) or P.get(2); D={j:{int(r[1]):r for r in R[R[:,0]==j]} for j in range(1,k+1)}; G=[g for g in P[k] if all(g in D[j] for j in range(1,k+1)) and g in base]
            if len(G)<30: continue
            c=lambda v:np.array(v,float)-np.mean(v); x=np.array([D[1][g][2] for g in G]); s=np.array([np.mean([D[j][g][6] for j in range(1,k)])for g in G])-x; A.append((np.c_[c([base[g] for g in G])/1000,c(s)],c([P[k][g] for g in G]))); B.append((np.c_[c(x),c([P[k][g] for g in G])/1000],c([D[k][g][5] for g in G])))
        print(f'round {k}, {len(A)} events: price change per $1,000 of round 1 price | per stroke a round better than expected so far ($): {fmt(est(A),0)}'); print(f'   points next round: per stroke of Data Golf | per $1,000 of price: {fmt(est(B))}')
