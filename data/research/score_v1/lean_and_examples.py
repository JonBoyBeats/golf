"""Simplest version (equal weights). Where should we lean on it, does leaning there differ by more than luck, the funnel, and real golfers from 2024."""
import numpy as np, score as V, json, gzip
R,d,n,x,y,yr,hc=V.R,V.d,V.n,V.x,V.y,V.yr,V.hc; a=V.A['equal']; rng=np.random.default_rng(2)
rank=np.zeros(n); size=np.zeros(n)
for i in R.idx: rank[i]=len(i)-V.rk(x[i]); size[i]=len(i)
big=size>=100; hi=big&(rank<=30); lo=big&(rank>30); f=lambda b,yb:f'{b[0]:+.2f} [{b[1]:+.2f}, {b[2]:+.2f}] {np.round(yb,1).tolist()}'
print('EQUAL WEIGHTS, 100+ golfer fields: strokes delivered per stroke promised; near-even pairs won')
for l,m in (('ranked 1-15',big&(rank<=15)),('ranked 16-30',hi&(rank>15)),('ranked 31-50',lo&(rank<=50)),('ranked 51-80',lo&(rank>50)&(rank<=80)),('ranked 81+',lo&(rank>80)),('top 30 together',hi),('31 and below together',lo)):
    b,yb=V.slope(a,m); c,yc,N=V.close(a,m); print(f'  {l:22} {f(b,yb)} | {c[0]:.1f}% [{c[1]:.1f}, {c[2]:.1f}] {np.round(yc,1).tolist()}')
W=[]
for i in R.idx:
    if not big[i[0]]: continue
    r=[]
    for m in (hi,lo): k=i[m[i]]; u=a[k]-a[k].mean(); t=(y-x)[k]; r+=[u@(t-t.mean()),u@u]
    W.append(r)
b=V.bs(W,lambda T:T[:,2].sum()/T[:,3].sum()-T[:,0].sum()/T[:,1].sum(),2000); print(f'  gap between the two groups {b[0]:+.2f} [{b[1]:+.2f}, {b[2]:+.2f}]')
top=lambda v,q=.8:V_top(v,q)
def V_top(v,q):
    m=np.zeros(n,bool)
    for i in R.idx:
        k=i[~np.isnan(v[i])]
        if len(k)>=20: m[k]=v[k]>=np.quantile(v[k],q)
    return m
bomb,vol,ch=V_top(V.R3.Z[:,5],.8),V_top(-V.R4.Z[:,0],.8),V_top(V.R5.Z[:,4],.8)&(V.tier==1); like=V_top(a,.8); dis=V_top(-a,.8); tag=bomb|vol|ch
r20=d['t20']-d['p20']; r20=r20-r20.mean(); rc=d['cut']-d['pc']; rc=rc-rc[hc].mean()
def g(v,m): b=V.bs([(v[i][m[i]].sum(),m[i].sum()) for i in R.idx],lambda T:100*T[:,0].sum()/max(T[:,1].sum(),1)); return '%+.1f [%+.1f, %+.1f]'%b
print('\nTHE FUNNEL, extra beyond Data Golf')
for l,m in (('liked by score',like),('liked, no tag',like&~tag),('tag, not liked',tag&~like),('liked and tagged',like&tag),('liked and tagged, top quarter',like&tag&(V.tier==0)),('liked and tagged, middle half',like&tag&(V.tier==1)),('least liked, no tag',dis&~tag)):
    print(f'  {l:32}{m.sum()/len(R.idx):4.0f} a week | top 20 said {100*d["p20"][m].mean():.1f}% got {100*d["t20"][m].mean():.1f}% extra {g(r20,m)} by year '+' '.join(f'{100*r20[m&(yr==q)].mean():+.1f}' for q in range(2020,2025))+f' | made cut {g(rc,m&hc)}')
nm={}; ev={}; fin={}
from datetime import date
for e in json.load(gzip.open(R.A.H/'rounds/pga_2024.json.gz')).values():
    q=date.fromisoformat(e['event_completed']).toordinal(); 
    for s in e['scores']: ev[s['dg_id'],q]=(e['event_name'],s['fin_text'],s['player_name'])
c=np.where((yr==2024)&like&tag&(V.tier==1))[0]; c=c[np.argsort(-a[c])][:12]
print('\n2024, middle of the field, the 12 the score liked most that also had a tag (all shown, hits and misses)')
for j in c: e=ev[int(d['id'][j]),int(d['end'][j])]; print(f'  {e[2]:26}{e[0][:34]:36} Data Golf rank {int(rank[j])+0:3}  top 20 chance {100*d["p20"][j]:.0f}%  finished {e[1]}  tags:',', '.join(t for t,m in (('bomber',bomb),('volatile',vol),('course history',ch)) if m[j]))
