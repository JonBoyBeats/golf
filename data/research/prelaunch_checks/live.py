"""Two checks before launch, locked version 1 untouched: does JBB hold up in January and February, and how many golfers can it not see?"""
import sys,numpy as np
from pathlib import Path
from datetime import date
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'score_v1')); import locked as L
O=L.run([2020,2021,2022,2023,2024])+L.run([2025,2026]); ev,G,LAST=L.load(2026); BB={y:L.betsperts(y-1) for y in range(2020,2027)}
for r in O:
    r['mon']=date.fromordinal(r['end']).month; f=np.zeros(len(r['ids']),bool); s=f.copy(); tr=np.zeros(len(f))
    for j,g in enumerate(r['ids']):
        h=G.get(g); 
        if h is not None: h=h[(h[:,0]<r['end']-3)&~np.isnan(h[:,2])]; t=h[-50:]; tr[j]=len(h); f[j]=len(t)==50 and t[-12,0]>=r['end']-270
        b=BB[r['year']].get(L.nm(r['names'][j]),{}); s[j]=not np.isnan(b.get('3-5 ft',np.nan))
    r.update(form=f,putt=s,tracked=tr)
S=[('January',lambda r:r['mon']==1),('February',lambda r:r['mon']==2),('March to August',lambda r:3<=r['mon']<=8),('September to December',lambda r:r['mon']>=9),('January and February',lambda r:r['mon']<=2),('rest of the year',lambda r:r['mon']>2)]
pc=lambda T:100*T[:,0].sum()/max(T[:,1].sum(),1); show=lambda W:'%+.1f [%+.1f, %+.1f]'%L.boot(W,pc)[:3]
print('1. TIME OF YEAR (ranked 31+, no majors; close calls won %, then extra points beyond Data Golf)')
for l,w in S:
    o=[r for r in O if w(r)]; lv=lambda r:r['live']
    print(f'  {l:24}{len(o):4} events | close calls {show(L.pairs(o,lv))} | JBB liked: top 20 {show(L.extra(o,lambda r:r["live"]&r["like"],"t20","p20"))}, made cut {show(L.extra(o,lambda r:r["live"]&r["like"],"cut","pc",True))} | disliked made cut {show(L.extra(o,lambda r:r["arrow"]==-1,"cut","pc",True))}')
def gap(a,b,f):
    rng=np.random.default_rng(3); A,B=np.array(f(a),float),np.array(f(b),float); d=[pc(A[rng.integers(0,len(A),len(A))])-pc(B[rng.integers(0,len(B),len(B))]) for _ in range(2000)]; return '%+.1f [%+.1f, %+.1f]'%(pc(A)-pc(B),*np.percentile(d,[5,95]))
a=[r for r in O if r['mon']<=2]; b=[r for r in O if r['mon']>2]; print('  Jan-Feb minus the rest, close calls',gap(a,b,lambda o:L.pairs(o,lambda r:r['live'])))
print('  close calls in Jan-Feb by year',{y:round(pc(np.array(L.pairs([r for r in a if r['year']==y],lambda r:r['live']),float)),1) for y in range(2020,2027)})
def dg(o):                                                # how well Data Golf itself sorts
    c=lambda u,v:np.corrcoef(np.argsort(np.argsort(u)),np.argsort(np.argsort(v)))[0,1]; return np.mean([c(r['x'][k],r['sg'][k]) for r in o for k in [~np.isnan(r['sg'])]])
print(f'  Data Golf itself, sorting the field: Jan-Feb {dg(a):.3f}, rest {dg(b):.3f}')
print('\n2. BLIND SPOTS: share of the field'); 
for l,w in S[:4]+[('The American Express',lambda r:'American Express' in r['event'])]:
    o=[r for r in O if w(r)]; m=lambda f:100*np.mean([f(r).mean() for r in o]); print(f'  {l:24}no form pieces {m(lambda r:~r["form"]):.0f}%  no short putting {m(lambda r:~r["putt"]):.0f}%  neither {m(lambda r:~r["form"]&~r["putt"]):.0f}%  | of golfers ranked 31-100: no form {m(lambda r:(~r["form"])[(r["rank"]>30)&(r["rank"]<=100)]):.0f}%')
for r in O:
    if 'American Express' in r['event']: print('    ',r['year'],r['event'],len(r['ids']),'golfers, blind on form',int((~r['form']).sum()),'neither',int((~r['form']&~r['putt']).sum()))
n=np.concatenate([r['tracked'][~r['form']] for r in O]); print('  why no form: under 50 tracked rounds %.0f%%, has 50 but too few lately %.0f%%'%(100*(n<50).mean(),100*(n>=50).mean()))
print('\n3. DOES JBB WORK BETTER WHERE IT CAN SEE? ranked 31+, no majors')
for l,w in (('sees form and putting',lambda r:r['form']&r['putt']),('sees form only',lambda r:r['form']&~r['putt']),('no form pieces',lambda r:~r['form'])):
    print(f'  {l:24}close calls {show(L.pairs(O,lambda r:r["live"]&w(r)))} | disliked made cut {show(L.extra(O,lambda r:(r["arrow"]==-1)&w(r),"cut","pc",True))} | liked top 20 {show(L.extra(O,lambda r:r["live"]&r["like"]&w(r),"t20","p20"))} | everyone made cut {show(L.extra(O,lambda r:r["live"]&w(r),"cut","pc",True))}')
q=np.concatenate([100*(np.argsort(np.argsort(r['raw'],kind='stable'),kind='stable')/(len(r['raw'])-1))[~r['form']&~r['putt']] for r in O]); print('  JBB number golfers it cannot see end up with: middle half %.0f to %.0f, share 80+ %.0f%%, share 20 or less %.0f%%'%(*np.percentile(q,[25,75]),100*(q>=80).mean(),100*(q<=20).mean()))
