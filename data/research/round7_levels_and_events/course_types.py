"""Jon's follow-up: long vs short and technical vs open courses, plus penalty-heavy vs clean. 2020-2024, labels from earlier years only.
Technical = hard-to-hit fairways + hard-to-hit greens + short for its par, added up; top third against bottom third (open)."""
from common import *
from collections import Counter
K=len(R.idx); T=np.full((K,4),np.nan)
for u,i in enumerate(R.idx):
    c=Counter(k for j in i for k in V.R5.CR.get(('g',int(d['id'][j]),d['end'][j]),())); cs=[k for k,v in c.items() if v>=len(i)*.2]; q=int(yr[i[0]])
    T[u]=[V.R5.lab(cs,q,f) for f in (lambda r:r['yardage']/r['par'] if r.get('yardage') and r.get('par') else None,lambda r:r.get('adj_driving_accuracy'),lambda r:r.get('adj_gir'),lambda r:r.get('adj_penalties'))]
z=(T-np.nanmean(T,0))/np.nanstd(T,0); tech=-z[:,1]-z[:,2]-z[:,0]; th=lambda v:(v>=np.nanquantile(v,2/3),v<=np.nanquantile(v,1/3)); G={'long vs short courses':th(T[:,0]),'technical vs open courses':th(tech),'penalty-heavy vs clean courses':th(T[:,3])}; far=tot=0
USE=['Tee to green form','3+ rounds, last 12','Short putting','Time off (played last week)','Our score','Driving distance','More double bogeys','Course history']
for g,(A,B) in G.items():
    ex=lambda m:', '.join(k for k,_ in Counter(name[u] for u in np.where(m)[0]).most_common(5)); print(f'\n{g} ({A.sum()} vs {B.sum()} events)\n  first group e.g. {ex(A)}\n  second group e.g. {ex(B)}\n  strokes a round per step | top 20 points per step | made cut points per step; * = gap clears zero')
    for s in USE:
        r=[]
        for Yv,p,k,m in ((y,prob[:,2],1,np.ones(n,bool)),(top[:,2]-prob[:,2],prob[:,2],100,np.ones(n,bool)),(top[:,0]-prob[:,0],prob[:,0],100,d['hascut']==1)):
            p1,s1=slope(Yv,p,ST[s],A[E]&m); p2,s2=slope(Yv,p,ST[s],B[E]&m); q=abs(p1-p2)>1.645*np.hypot(s1,s2); tot+=1; far+=q; r.append(f'{k*p1:+.2f} vs {k*p2:+.2f} gap {k*(p1-p2):+.2f} +/-{1.645*k*np.hypot(s1,s2):.2f}{"*" if q else " "}')
        print(f'  {s:28}'+' | '.join(r))
print(f'\n{far} of {tot} gaps clear zero; luck alone would give about {tot*.1:.0f}')
