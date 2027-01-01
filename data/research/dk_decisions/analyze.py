"""Does our stuff (Data Golf, JBB, Floor, Ceiling, Tags) lead to good DraftKings decisions, with no projections? Locked version 1, nothing tuned.
Peers: everyone priced within $300, widened by $100 until there are at least 5, and never more than the 10 nearest. Salary only decides who is compared.
Graded on DraftKings points against those peers, and on big scores (top tenth of the slate). 'Gap' is Data Golf strokes a round above the peer average.
Gap, points and big scores are all judged against what each golfer's own price normally brings, so the priciest golfer in a tier gets no head start.
Ownership here is the real number from a big contest, known only after lock; live we would only have a guess."""
import sys,json,gzip,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'score_v1')); import locked as L
K=L.H/'dk'; pct=lambda v:100*np.argsort(np.argsort(v,kind='stable'),kind='stable')/(len(v)-1)
def build():
    O=[]; f={}
    for q in sorted(K.glob('*.gz')):
        d=L.rd(q); f[L.D(d['event_completed'])]=f.get(L.D(d['event_completed']),[])+[d]
    for r in L.run([2020,2021,2022,2023,2024])+L.run([2025,2026]):
        ids=[int(g) for g in r['ids']]; best=max(f.get(r['end'],[]),key=lambda d:len(set(ids)&{p['dg_id'] for p in d['dfs_points']}),default=None)
        if best is None: continue
        D={p['dg_id']:p for p in best['dfs_points'] if p.get('salary')}; k=np.array([g in D for g in ids])
        if k.sum()<40: continue
        g=lambda c:np.array([D[i].get(c) if i in D and D[i].get(c) is not None else np.nan for i in ids],float)
        o=dict(year=r['year'],event=r['event'],major=r['major'],sal=g('salary')[k],pts=g('total_pts')[k],own=100*g('ownership')[k],x=r['x'][k],rank=r['rank'][k],jbb=pct(r['raw'])[k],floor=pct(r['floorv'])[k],ceil=pct(r['ceilv'])[k],vol=r['tags']['Volatile'][k],names=[n for n,z in zip(r['names'],k) if z])
        o['big']=(o['pts']>=np.quantile(o['pts'],.9)).astype(float); O.append(o)
    f=lambda o:np.c_[np.ones(len(o['sal'])),(s:=(o['sal']-7500)/1000),s**2,s**3]; X=np.concatenate([f(o) for o in O])   # what each price normally brings, all events together
    C={c:np.linalg.lstsq(X,np.concatenate([o[c]-o[c].mean() for o in O]),rcond=None)[0] for c in ('pts','big','x')}
    for o in O:
        n=len(o['sal']); R={c:o[c]-f(o)@C[c] for c in C}; G=np.full((n,8),np.nan); o['peers']=np.zeros(n)
        for j in range(n):
            a=abs(o['sal']-o['sal'][j]); a[j]=1e9; w=300
            while (a<=w).sum()<5: w+=100
            p=np.argsort(a,kind='stable')[:min(10,int((a<=w).sum()))]; o['peers'][j]=len(p); G[j]=[R['x'][j]-R['x'][p].mean(),R['pts'][j]-R['pts'][p].mean(),100*(R['big'][j]-R['big'][p].mean()),(o['x'][p]<o['x'][j]).mean(),o['x'][p].std(),o['own'][j]-np.nanmean(o['own'][p]) if (~np.isnan(o['own'][p])).any() else np.nan,o['jbb'][j]-o['jbb'][p].mean(),o['sal'][p].std()]
        o['gap'],o['dp'],o['db'],o['above'],o['sd'],o['down'],o['dj'],_=G.T
    return O
def line(l,O,who):
    W=[]
    for o in O:
        m=who(o)&~np.isnan(o['dp']); W.append((o['dp'][m].sum(),o['db'][m].sum(),m.sum(),(100*o['big'][m]).sum(),o['year']))
    W=np.array(W,float); rng=np.random.default_rng(2); B=W[rng.integers(0,len(W),(1000,len(W)))].sum(1); S=W.sum(0)
    if S[2]<30: print(f'  {l:58} too few ({int(S[2])})'); return
    c=lambda k:f'{S[k]/S[2]:+5.1f} [{np.nanpercentile(B[:,k]/B[:,2],5):+.1f}, {np.nanpercentile(B[:,k]/B[:,2],95):+.1f}]'
    N=W[W[:,4]>=2025].sum(0); print(f'  {l:58}{S[2]/len(W):5.1f} a week | points vs peers {c(0)} | big score {S[3]/S[2]:4.1f}%, vs peers {c(1)} | 2025-26 only {N[0]/max(N[2],1):+.1f}, {N[1]/max(N[2],1):+.1f}')
if __name__=='__main__':
    O=build(); al=lambda o:np.ones(len(o['x']),bool); print(len(O),'events; median peers',np.median(np.concatenate([o['peers'] for o in O])),'; average DK points',round(np.nanmean(np.concatenate([o['pts'] for o in O])),1),'; ownership in',sum((~np.isnan(o['own'])).any() for o in O))
    bands=(('$9,000+',lambda o:o['sal']>=9000),('$7,500-8,900',lambda o:(o['sal']>=7500)&(o['sal']<9000)),('under $7,500',lambda o:o['sal']<7500))
    print('\n1. DOES DATA GOLF SEPARATE PEERS? by gap to the peer average')
    for l,a,b in (('0.50+ above',.5,9),('0.25 to 0.50 above',.25,.5),('0.10 to 0.25 above',.1,.25),('about even',-.1,.1),('0.10 to 0.25 below',-.25,-.1),('0.25 to 0.50 below',-.5,-.25),('0.50+ below',-9,-.5)): line(l,O,lambda o,a=a,b=b:(o['gap']>=a)&(o['gap']<b))
    print('\n2. CLOSE ON DATA GOLF (within 0.15 of peers): what do the other columns do?'); cl=lambda o:abs(o['gap'])<.15
    for c,n in (('jbb','JBB'),('floor','Floor'),('ceil','Ceiling')):
        line(f'{n} 80+',O,lambda o,c=c:cl(o)&(o[c]>=80)); line(f'{n} 20 or less',O,lambda o,c=c:cl(o)&(o[c]<=20))
    line('JBB 80+ and Ceiling 80+',O,lambda o:cl(o)&(o['jbb']>=80)&(o['ceil']>=80)); line('JBB 20- and Ceiling 20-',O,lambda o:cl(o)&(o['jbb']<=20)&(o['ceil']<=20))
    for b,w in bands: line(f'JBB 80+, {b}',O,lambda o,w=w:cl(o)&w(o)&(o['jbb']>=80)); line(f'JBB 20 or less, {b}',O,lambda o,w=w:cl(o)&w(o)&(o['jbb']<=20))
    print('\n3. SEPARATORS (0.25+ above peers): does JBB support matter?'); sp=lambda o:o['gap']>=.25
    for l,m in (('JBB 60+ (supports)',lambda o:o['jbb']>=60),('JBB 40 to 60',lambda o:(o['jbb']>40)&(o['jbb']<60)),('JBB 40 or less (does not)',lambda o:o['jbb']<=40)):
        line(l,O,lambda o,m=m:sp(o)&m(o))
        for b,w in bands: line(f'   {b}',O,lambda o,m=m,w=w:sp(o)&m(o)&w(o))
    print('\n4. CORE: five a week. Biggest Data Golf gaps to peers, $7,500+')
    def best(o,key,m,k=5): s=np.where(m,key,-1e9); i=np.argsort(-s)[:k]; z=np.zeros(len(s),bool); z[i[s[i]>-1e8]]=True; return z
    hi=lambda o:o['sal']>=7500; line('by Data Golf gap alone',O,lambda o:best(o,o['gap'],hi(o))); line('by gap plus the JBB nudge (locked size)',O,lambda o:best(o,o['gap']+.16*(o['jbb']-50)/80,hi(o))); line('by gap, JBB 40+ only',O,lambda o:best(o,o['gap'],hi(o)&(o['jbb']>=40))); line('by gap, JBB and Floor 40+',O,lambda o:best(o,o['gap'],hi(o)&(o['jbb']>=40)&(o['floor']>=40))); line('what the public liked: five highest owned',O,lambda o:best(o,np.nan_to_num(o['own'],nan=-1e9),hi(o)))
    print('\n5. PIECES: under 8% owned and owned less than peers'); lo=lambda o:(o['own']<8)&(o['down']<0)
    line('all of them',O,lo); line('Data Golf 0.15+ above peers',O,lambda o:lo(o)&(o['gap']>=.15)); line('  and JBB 60+',O,lambda o:lo(o)&(o['gap']>=.15)&(o['jbb']>=60)); line('not below peers, JBB 80+',O,lambda o:lo(o)&(o['gap']>=0)&(o['jbb']>=80)); line('not below peers, Ceiling 80+',O,lambda o:lo(o)&(o['gap']>=0)&(o['ceil']>=80)); line('not below peers, JBB 80+ and Volatile',O,lambda o:lo(o)&(o['gap']>=0)&(o['jbb']>=80)&o['vol'])
    print('\n6. FADES: ten highest owned each week'); po=lambda o:best(o,np.nan_to_num(o['own'],nan=-1e9),al(o)&~np.isnan(o['own']),10)
    line('all ten',O,po)
    for l,m in (('Data Golf 0.25+ above peers',lambda o:o['gap']>=.25),('Data Golf 0 to 0.25 above',lambda o:(o['gap']>=0)&(o['gap']<.25)),('Data Golf below peers',lambda o:o['gap']<0),('below 0.10 above, JBB 40 or less',lambda o:(o['gap']<.1)&(o['jbb']<=40)),('below 0.10 above, JBB 60+',lambda o:(o['gap']<.1)&(o['jbb']>=60)),('Floor 20 or less',lambda o:o['floor']<=20),('JBB 20 or less, any gap',lambda o:o['jbb']<=20)): line(l,O,lambda o,m=m:po(o)&m(o))
