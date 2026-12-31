import sys,json,gzip,numpy as np
from pathlib import Path
P=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(P/'score_v1')); import score as V
R,d,n,x,y,yr=V.R,V.d,V.n,V.x,V.y,V.yr; E=d['ev'].astype(int); a=V.A['equal']; top=np.zeros((n,5)); prob=np.zeros((n,5)); name=['']*len(R.idx); LV=['made cut','top 30','top 20','top 10','top 5']
ev,_=R.A.rounds(); by={}                                    # Data Golf's own chances and dead-heat results at every level
from datetime import date
for (yy,eid),e in ev.items():
    f=R.A.H/f'predictions/{yy}_{eid}.json.gz'
    if f.exists(): by[date.fromisoformat(e['event_completed']).toordinal(),len(e['scores']),eid]=(e,json.load(gzip.open(f)))
def res(e):
    pos={}
    for s in e['scores']:
        q=s['fin_text'].lstrip('T'); q.isdigit() and pos.__setitem__(int(q),pos.get(int(q),0)+1)
    return {s['dg_id']:{c:(min(1,max(0,c-int(q)+1)/pos[int(q)]) if (q:=s['fin_text'].lstrip('T')).isdigit() else 0.) for c in (30,20,10,5)} for s in e['scores']}
for u,i in enumerate(R.idx):
    ids=set(d['id'][i].astype(int)); best=max((k for k in by if k[0]==d['end'][i[0]]),key=lambda k:len(ids&{s['dg_id'] for s in by[k][0]['scores']})); e,pr=by[best]; name[u]=e['event_name']; W=res(e); Q={q['dg_id']:q for q in pr['baseline_history_fit']}
    for j in i:
        g=int(d['id'][j]); prob[j]=[d['pc'][j]]+[Q[g][f'top_{c}'] for c in (30,20,10,5)]; top[j]=[d['cut'][j]]+[W[g][c] for c in (30,20,10,5)]
assert abs(prob[:,2]-d['p20']).max()<1e-9
ST={'Tee to green form':V.S[:,0],'3+ rounds, last 12':V.S[:,1],'Short putting':V.S[:,2],'Time off (played last week)':V.S[:,3],'Our score':a/a.std(),'Driving distance':V.R3.Z[:,5],'More double bogeys':-V.R4.Z[:,0],'Course history':V.R5.Z[:,4],'Birdie rate':V.R3.Z[:,0],'Great shots':V.R3.Z[:,2],'Fewer poor shots':V.R4.Z[:,1],'Fewer 3-putts':V.R4.Z[:,2],'Good drive %':V.R4.Z[:,3],'Scrambling, short grass':V.M.Z[:,5],'Putts 25+ ft':V.M.Z[:,10],'Chances inside 15 ft':V.R3.Z[:,3]}
def prep(Yv,p,z,m):                                         # per event: take out Data Golf's rating and odds, return sums for a slope and its clustered error
    m=m&~np.isnan(z); C=np.c_[x,p,x**2,z,Yv][m]; e=E[m]; k=np.bincount(e,minlength=len(R.idx)); M=np.stack([np.bincount(e,weights=c,minlength=len(R.idx)) for c in C.T],1)/np.maximum(k,1)[:,None]; C=C-M[e]
    B=np.linalg.lstsq(C[:,:3],C[:,3:],rcond=None)[0]; r=C[:,3:]-C[:,:3]@B; return r[:,0],r[:,1],e
def slope(Yv,p,z,m):
    u,t,e=prep(Yv,p,z,m); s=u@u; b=u@t/s; g=np.bincount(e,weights=u*(t-b*u)); return b,np.sqrt((g**2).sum())/s
