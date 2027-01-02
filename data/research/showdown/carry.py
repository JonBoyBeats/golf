"""What does this week's play add to the pre-tournament number, round by round? 2020 to 2024, full-field cut events."""
import pickle,numpy as np
X=pickle.load(open('/tmp/claude-0/s/081726653978/scratchpad/showdown.pkl','rb')); X=[e for e in X if e['hascut']]; rng=np.random.default_rng(0); CAT=('off the tee','approach','around green','putting')
def table(e):                                              # strokes gained in each round against a full field: day average for that course, plus how good that day's golfers were
    R=e['rows']; D={}
    for k in range(1,5):
        for c in set(R[R[:,0]==k,3]):
            q=R[(R[:,0]==k)&(R[:,3]==c)]
            if len(q)<20: continue
            mx=q[:,2].mean(); mp=q[:,5].mean()
            for r in q: D.setdefault(r[1],{'x':r[2]})[k]=dict(sg=r[6]-q[:,6].mean()+mx,pts=r[5]-mp,cat=r[7:11]-np.nanmean(q[:,7:11],0) if (~np.isnan(q[:,7])).mean()>.8 else np.full(4,np.nan),tee=r[11],c=c,par=r[4],hole=r[12])
    return D
T=[table(e) for e in X]; Y=np.array([e['year'] for e in X])
def rows(k,need=None):                                     # for round k: target, pre-tournament number, average surprise so far, its parts, place, tee time; all centred within the round
    out=[]
    for i,D in enumerate(T):
        G=[d for d in D.values() if all(j in d for j in range(1,k+1))]
        if len(G)<40: continue
        x=np.array([d['x'] for d in G]); s=np.array([np.mean([d[j]['sg'] for j in range(1,k)])-d['x'] for d in G]); last=np.array([d[k-1]['sg']-d['x'] for d in G]); ct=np.array([np.mean([d[j]['cat'] for j in range(1,k)],0) for d in G]); tot=np.array([sum(d[j]['sg'] for j in range(1,k)) for d in G]); y=np.array([d[k]['sg'] for d in G]); p=np.array([d[k]['pts'] for d in G]); tee=np.array([d[k]['tee'] for d in G]); rk=np.argsort(np.argsort(-tot))+1; c=lambda v:v-np.nanmean(v,0)
        out.append(dict(i=i,y=c(y),p=c(p),x=c(x),s=c(s),last=c(last),cat=ct,tee=tee,rk=rk,n=len(G)))
    return out
def ols(Q,f,t='y'): A=np.concatenate([f(q) for q in Q]); b=np.concatenate([q[t] for q in Q]); ok=~np.isnan(A).any(1); return np.linalg.lstsq(A[ok],b[ok],rcond=None)[0]
def boot(Q,f,t='y',B=300):
    S=[]; 
    for q in Q: A=f(q); ok=~np.isnan(A).any(1); S.append((A[ok].T@A[ok],A[ok].T@q[t][ok]))
    M=np.array([a for a,_ in S]); V=np.array([b for _,b in S]); I=rng.integers(0,len(Q),(B,len(Q))); Z=np.array([np.linalg.solve(M[j].sum(0),V[j].sum(0)) for j in I]); return np.linalg.solve(M.sum(0),V.sum(0)),np.percentile(Z,5,0),np.percentile(Z,95,0)
say=lambda b:'  '.join(f'{m:+.3f} [{l:+.3f}, {h:+.3f}]' for m,l,h in zip(*b))
if __name__=='__main__':
    for k in (2,3,4):
        Q=rows(k); print(f'\nROUND {k}: {len(Q)} events, {sum(q["n"] for q in Q)} rounds. One extra stroke a round...'); print('  pre-tournament number | playing better than it so far (avg a round):',say(boot(Q,lambda q:np.c_[q['x'],q['s']])))
        print('  same, showdown points:                                            ',say(boot(Q,lambda q:np.c_[q['x'],q['s']],'p')))
        if k>2: print('  extra weight on the latest round:',say(boot(Q,lambda q:np.c_[q['x'],q['s'],q['last']-q['s']])))
        P=[q for q in Q if (~np.isnan(q['cat'][:,0])).mean()>.5]; f=lambda q:np.c_[q['x'],q['cat']-np.nanmean(q['cat'],0)]; b=boot(P,f); print(f'  by type ({len(P)} events), weight on strokes gained so far:'); [print(f'     {n:14}{b[0][j+1]:+.3f} [{b[1][j+1]:+.3f}, {b[2][j+1]:+.3f}]') for j,n in enumerate(CAT)]
        L=lambda q:np.c_[q['x'],q['s'],(q['rk']<=5)-(q['rk']<=5).mean(),((q['rk']>5)&(q['rk']<=15))-((q['rk']>5)&(q['rk']<=15)).mean()]; b=boot(Q,L); print('  leaders, beyond what their play says: top 5 %+.2f [%+.2f, %+.2f], 6 to 15 %+.2f [%+.2f, %+.2f] strokes'%(b[0][2],b[1][2],b[2][2],b[0][3],b[1][3],b[2][3]))
        t=[]
        for q in Q:
            m=~np.isnan(q['tee'])
            if m.sum()<40: continue
            r=q['y']-1.0*q['x']; h=np.nanmedian(q['tee']); t.append(r[m&(q['tee']<=h)].mean()-r[m&(q['tee']>h)].mean())
        t=np.array(t); B=t[rng.integers(0,len(t),(2000,len(t)))].mean(1); print('  early half minus late half: average %+.2f [%+.2f, %+.2f] strokes; a typical week it is %.2f either way'%(t.mean(),*np.percentile(B,[5,95]),np.abs(t).mean()))
    # what a picker gains: average points of the best six by each method, fit on other years
    print('\nTOP 12 GOLFERS BY EACH METHOD, showdown points above the field that day (blend fit on other years)')
    for k in (2,3,4):
        Q=rows(k); M={'pre-tournament number':[], 'blend with this week':[], 'blend by type of play':[], 'chase: half weight on this week':[], 'chase: best so far only':[]}
        for q in Q:
            o=[z for z in Q if Y[z['i']]!=Y[q['i']]]; 
            if not hasattr(rows,'c'): rows.c={}
            key=(k,Y[q['i']])
            if key not in rows.c: rows.c[key]=(ols(o,lambda z:np.c_[z['x'],z['s']]),ols([z for z in o if (~np.isnan(z['cat'][:,0])).mean()>.5],lambda z:np.c_[z['x'],z['cat']-np.nanmean(z['cat'],0)]))
            b1,b2=rows.c[key]; c=np.nan_to_num(q['cat']-(np.nanmean(q['cat'],0) if (~np.isnan(q['cat'])).any() else 0)); has=(~np.isnan(q['cat'][:,0])).mean()>.5; V=[q['x'],np.c_[q['x'],q['s']]@b1,np.c_[q['x'],c]@b2 if has else np.c_[q['x'],q['s']]@b1,q['x']+.5*q['s'],q['x']+q['s']]
            for n,v in zip(M,V): M[n].append(q['p'][np.argsort(-v)[:12]].mean())
        b=np.array(M['pre-tournament number'])
        for n,v in M.items(): v=np.array(v); d=v-b; J=d[rng.integers(0,len(d),(2000,len(d)))].mean(1); print(f'  R{k} {n:34}{v.mean():+.2f}   vs pre-tournament {d.mean():+.2f} [{np.percentile(J,5):+.2f}, {np.percentile(J,95):+.2f}]')
