"""Tee times: split the effect of playing late from being a leader. Early = first half of the day's tee times."""
from carry import *
def early(q): h=np.nanmedian(q['tee']); e=np.where(np.isnan(q['tee']),.5,(q['tee']<=h)*1.); return e-e.mean()
def slot(q): m=np.nan_to_num(q['tee'],nan=np.nanmedian(q['tee'])); r=np.argsort(np.argsort(m))/len(m); return r-r.mean()
if __name__=='__main__':
    for k in (2,3,4):
        Q=[q for q in rows(k) if (~np.isnan(q['tee'])).sum()>=40 and np.nanstd(q['tee'])>20]; print(f'ROUND {k}, {len(Q)} events'); print('  strokes: pre-tournament | this week so far | early tee time:',say(boot(Q,lambda q:np.c_[q['x'],q['s'],early(q)]))); print('  points:  pre-tournament | this week so far | early tee time:',say(boot(Q,lambda q:np.c_[q['x'],q['s'],early(q)],'p')))
        f=lambda q:np.c_[q['x'],q['s'],early(q),(q['rk']<=5)-(q['rk']<=5).mean(),((q['rk']>5)&(q['rk']<=15))-((q['rk']>5)&(q['rk']<=15)).mean()]; b=boot(Q,f); print('  leaders once tee time is counted: top 5 %+.2f [%+.2f, %+.2f], 6 to 15 %+.2f [%+.2f, %+.2f]'%(b[0][3],b[1][3],b[2][3],b[0][4],b[1][4],b[2][4]))
        P=[q for q in Q if (~np.isnan(q['cat'][:,0])).mean()>.5]; b=boot(P,lambda q:np.c_[q['x'],early(q),q['cat']-np.nanmean(q['cat'],0)]); print('  by type, tee time counted:',', '.join(f'{n} {b[0][j+2]:+.3f} [{b[1][j+2]:+.3f}, {b[2][j+2]:+.3f}]' for j,n in enumerate(CAT)))
    # round 1, and is the gap from morning to afternoon the same every year?
    for k in (1,2):
        g={};
        for i,D in enumerate(T):
            d=[v[k] | {'x':v['x']} for v in D.values() if k in v and not np.isnan(v[k]['tee'])]
            if len(d)<80: continue
            t=np.array([v['tee'] for v in d]); r=np.array([v['sg']-v['x'] for v in d]); h=np.median(t); g.setdefault(Y[i],[]).append(r[t<=h].mean()-r[t>h].mean())
        print(f'ROUND {k} early minus late by year:',{int(y):round(float(np.mean(v)),2) for y,v in sorted(g.items())},'| weeks early was better %.0f%%'%(100*np.mean([a>0 for v in g.values() for a in v])))
    # does the morning edge in round 1 repeat in round 2 (time of day), and what each picking rule earns when tee time is used
    print('\nTOP 12 by pre-tournament number, then with a tee time nudge (fit on other years), points above that day\'s field')
    for k in (2,3,4):
        Q=[q for q in rows(k) if (~np.isnan(q['tee'])).sum()>=40]; a=[];b=[]
        for y in sorted(set(Y)):
            w=ols([q for q in Q if Y[q['i']]!=y],lambda q:np.c_[q['x'],q['s'],early(q)])
            for q in Q:
                if Y[q['i']]==y: a.append(q['p'][np.argsort(-q['x'])[:12]].mean()); b.append(q['p'][np.argsort(-(np.c_[q['x'],q['s'],early(q)]@w))[:12]].mean())
        d=np.array(b)-np.array(a); J=d[rng.integers(0,len(d),(2000,len(d)))].mean(1); print(f'  R{k} {np.mean(a):+.2f} -> {np.mean(b):+.2f}   gain {d.mean():+.2f} [{np.percentile(J,5):+.2f}, {np.percentile(J,95):+.2f}]')
