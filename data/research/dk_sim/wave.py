"""How much do golfers in the same tee-time wave move together? First two rounds, PGA 2017-2026, strokes vs the field after taking out each golfer's own two-year level."""
import json,gzip,re,numpy as np
from pathlib import Path
H=Path(__file__).resolve().parents[2]/'datagolf/history/rounds'; rows=[]
def am(t):
    m=re.match(r'(\d+):(\d+)([ap])m',t or ''); return None if not m else int(m[1])%12+12*(m[3]=='p')<11
hist={}; EV=[]
for y in range(2017,2027):
    d=json.load(gzip.open(H/f'pga_{y}.json.gz')); EV+=sorted([e for e in d.values() if e.get('scores')],key=lambda e:e['event_completed'])
out=[]
for e in EV:
    g=[]
    for s in e['scores']:
        r1,r2=s.get('round_1'),s.get('round_2')
        if not r1 or not r2 or r1.get('sg_total') is None or r2.get('sg_total') is None: continue
        a,b=am(r1.get('teetime')),am(r2.get('teetime')); t=r1['sg_total']+r2['sg_total']; h=hist.setdefault(s['dg_id'],[])
        g.append((t,np.sum(h[-30:])/(len(h[-30:])+8) if h else -.8,0 if a and b is False else 1 if a is False and b else -1,r1['course_num']))
    for s in e['scores']:
        r1,r2=s.get('round_1'),s.get('round_2')
        if r1 and r2 and r1.get('sg_total') is not None and r2.get('sg_total') is not None: hist.setdefault(s['dg_id'],[]).append(r1['sg_total']+r2['sg_total'])
    if e['event_completed']<'2018' or len({x[3] for x in g})>1: continue
    g=np.array([x[:3] for x in g],float); 
    if len(g)<100 or (g[:,2]>=0).mean()<.9: continue
    g=g[g[:,2]>=0]; r=g[:,0]-g[:,1]; w=g[:,2]; A,B=r[w==0],r[w==1]
    if min(len(A),len(B))<40: continue
    gap=A.mean()-B.mean(); noise=A.var(ddof=1)/len(A)+B.var(ddof=1)/len(B); v=(A.var(ddof=1)+B.var(ddof=1))/2; out.append((gap,noise,v))
o=np.array(out); c=(o[:,0]**2-o[:,1])/4/(o[:,2]+o[:,0]**2/4); rng=np.random.default_rng(0); q=c[rng.integers(0,len(c),(4000,len(c)))].mean(1)
print(len(o),'two-wave events 2018-2026')
print(f'two golfers, same wave: correlation over two rounds {c.mean():+.3f} [{np.percentile(q,5):+.3f}, {np.percentile(q,95):+.3f}] (opposite waves: the same with a minus sign)')
print('true two-round gap between waves, typical size (luck removed):',round(float(np.sqrt((o[:,0]**2-o[:,1]).mean())),2),'strokes')
s=np.sort(c)[::-1]; print('by week, biggest tenth of weeks average',s[:len(s)//10].mean().round(3),'| share of weeks with a gap of 2+ strokes',(abs(o[:,0])>=2).mean().round(3),'1+',(abs(o[:,0])>=1).mean().round(3))
