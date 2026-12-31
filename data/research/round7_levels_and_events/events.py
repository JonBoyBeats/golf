"""Do pieces matter more at some tournaments? 2020-2024 only. Groups set beforehand: majors; hard vs easy courses (earlier years' scoring); strong vs weak fields. Plus: at which courses does course history repeat (2017-2024)?"""
from common import *
import json
CT=json.load(open(P.parent/'datagolf/course_table_by_year.json')); MJ=('Masters','PGA Championship','U.S. Open','Open Championship'); mj=np.array([any(k in s for k in MJ) and 'Players' not in s for s in name])
from collections import Counter
hard=np.full(len(R.idx),np.nan); fs=hard.copy()
for u,i in enumerate(R.idx):
    c=Counter(k for j in i for k in V.R5.CR.get(('g',int(d['id'][j]),d['end'][j]),())); hard[u]=V.R5.lab([k for k,v in c.items() if v>=len(i)*.2],int(yr[i[0]]),lambda r:r.get('adj_score_to_par')); fs[u]=np.mean([V.M.FS[k] for k in V.M.FS if k[0]==d['end'][i[0]]] if False else [max(v for k,v in V.M.FS.items() if k[0]==d['end'][i[0]])]) if len(i)<0 else np.nan
for u,i in enumerate(R.idx): fs[u]=np.mean(np.sort([ (lambda h:(h[-100:,4].sum()-20)/(len(h[-100:])+20))(H[H[:,0]<d['end'][j]-3]) if (H:=V.M.H.get(int(d['id'][j]))) is not None and (H[:,0]<d['end'][j]-3).any() else -1. for j in i]))
q1,q2=np.nanquantile(hard,[1/3,2/3]); f1,f2=np.quantile(fs,[1/3,2/3]); G={'majors vs the rest':(mj,~mj),'hard vs easy courses':(hard>=q2,hard<=q1),'strong vs weak fields':(fs>=f2,fs<=f1)}
print('majors in the window:',sorted(Counter(name[u] for u in np.where(mj)[0]).items())); USE=['Tee to green form','3+ rounds, last 12','Short putting','Time off (played last week)','Our score','Driving distance','More double bogeys','Course history']; al=np.ones(n,bool); cutm=d['hascut']==1; far=0;tot=0
for g,(A,B) in G.items():
    print(f'\n{g} ({A.sum()} vs {B.sum()} events): strokes a round per step | top 20 points per step; * = gap clears zero')
    for s in USE:
        r=[]
        for Yv,p,k in ((y,prob[:,2],1),(top[:,2]-prob[:,2],prob[:,2],100)):
            p1,s1=slope(Yv,p,ST[s],A[E]); p2,s2=slope(Yv,p,ST[s],B[E]); z=(p1-p2)/np.hypot(s1,s2); tot+=1; far+=abs(z)>1.645; r.append(f'{k*p1:+.2f} vs {k*p2:+.2f} gap {k*(p1-p2):+.2f} +/-{1.645*k*np.hypot(s1,s2):.2f}{"*" if abs(z)>1.645 else " "}')
        print(f'  {s:28}'+' | '.join(r))
print(f'\n{far} of {tot} gaps clear zero; luck alone would give about {tot*.1:.0f}')
print('\nDOES COURSE HISTORY REPEAT? For each past visit (4+ earlier rounds there), how much of a golfer\'s earlier edge at the course showed up again. 2017-2024, before Data Golf')
rows={}
for q,e in V.M.EV:
    for s in e['scores']:
        g=V.M.H.get(s['dg_id']); r=[s[f'round_{i}'] for i in (1,2) if s.get(f'round_{i}') and s[f'round_{i}'].get('sg_total') is not None]
        if g is None or len(r)<2: continue
        h=g[g[:,0]<q-3][-100:]
        if len(h)<30: continue
        rows.setdefault(r[0]['course_num'],[]).append((s['dg_id'],q,np.mean([k['sg_total'] for k in r])+h[-1,5]*0-((h[:,4].sum()-20)/(len(h)+20)),e['event_name']))
out=[]
for c,L in rows.items():
    m={}
    for q in {l[1] for l in L}: m[q]=np.mean([l[2] for l in L if l[1]==q])
    S={}
    for g,q,v,_ in L: S.setdefault(g,[]).append((q,v-m[q]))
    X=[];ev=[]
    for g,v in S.items():
        v.sort()
        for k in range(2,len(v)): X.append((np.mean([b for _,b in v[:k]]),v[k][1],v[k][0]))
    if len({t[2] for t in X})>=4 and len(X)>=120:
        X=np.array(X); u=X[:,0]-X[:,0].mean(); b=u@X[:,1]/(u@u); se=np.sqrt(((u*(X[:,1]-X[:,1].mean()-b*u))**2).sum())/(u@u); out.append((b,se,len(X),Counter(l[3] for l in L).most_common(1)[0][0]))
b,s=np.array([o[0] for o in out]),np.array([o[1] for o in out]); av=(b/s**2).sum()/(1/s**2).sum(); Qs=((b-av)**2/s**2).sum(); 
for o in sorted(out,reverse=True): print(f'  {o[3][:42]:44}{o[0]:+.2f} +/-{1.645*o[1]:.2f}  visits {o[2]}')
rng=np.random.default_rng(1); print(f'  average {av:+.2f} +/-{1.645/np.sqrt((1/s**2).sum()):.2f}; spread between courses vs luck: {Qs:.0f} against {len(b)-1} expected, beaten by luck {100*np.mean((rng.normal(size=(20000,len(b)))**2).sum(1)>Qs):.0f}% of the time (roughly)')
