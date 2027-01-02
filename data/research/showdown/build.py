"""One row per golfer per round: showdown points, strokes gained by type, tee time, and Data Golf's pre-tournament number. 2020 to 2024."""
import sys,re,pickle; from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'score_v1')); import locked as L,numpy as np
OUT='/tmp/claude-0/s/081726653978/scratchpad/showdown.pkl'; CAT=('sg_ott','sg_app','sg_arg','sg_putt')
def pstreak(n=20000,rng=np.random.default_rng(0)):          # chance of three straight birdies or better, if the birdies fall on random holes
    out=np.zeros(19)
    for b in range(3,13): h=np.argsort(rng.random((n,18)),1)<b; out[b]=(h[:,:-2]&h[:,1:-1]&h[:,2:]).any(1).mean()
    out[13:]=1; return out
PS=pstreak()
def mins(t): m=re.match(r'(\d+):(\d+)([ap])m',t or ''); return np.nan if not m else (int(m[1])%12+12*(m[3]=='p'))*60+int(m[2])
def sdpts(r): b=r['birdies']+r['eagles_or_better']; return 5.75*r['birdies']+11*r['eagles_or_better']+1.5*r['pars']-1.8*r['bogies']-3.9*r['doubles_or_worse']+5*PS[min(b,18)]+5*(r['bogies']+r['doubles_or_worse']==0)
def classic(r): return 3*r['birdies']+8*r['eagles_or_better']+.5*r['pars']-.5*r['bogies']-r['doubles_or_worse']
def make(years):
    ev,_,_=L.load(max(years)); R=L.run(years); out=[]
    for r in R:
        e=[v for (y,_),v in ev.items() if y==r['year'] and v['event_name']==r['event'] and L.D(v['event_completed'])==r['end']][0]; sc={s['dg_id']:s for s in e['scores']}; x=dict(zip(r['ids'],r['x'])); E=dict(year=r['year'],event=r['event'],end=r['end'],hascut=bool(r['hascut']),rows=[],classic={})
        for g in r['ids']:
            s=sc[g]; hist=[]; E['classic'][int(g)]=(sum(classic(s[f'round_{k}']) for k in range(1,5) if s.get(f'round_{k}') and s[f'round_{k}'].get('birdies') is not None),sum(PS[min(s[f'round_{k}']['birdies']+s[f'round_{k}']['eagles_or_better'],18)] for k in range(1,5) if s.get(f'round_{k}') and s[f'round_{k}'].get('birdies') is not None))
            for k in range(1,5):
                q=s.get(f'round_{k}')
                if not q or q.get('birdies') is None or q.get('sg_total') is None or sum(q[c] for c in('birdies','bogies','pars','eagles_or_better','doubles_or_worse'))!=18: continue
                E['rows'].append((k,int(g),x[g],q['course_num'],q['score']-q['course_par'],sdpts(q),q['sg_total'],*[np.nan if q.get(c) is None else q[c] for c in CAT],mins(q.get('teetime')),q.get('start_hole') or 1))
        E['rows']=np.array(E['rows'],float); out.append(E)
    return out
if __name__=='__main__':
    X=make([2020,2021,2022,2023,2024]); pickle.dump(X,open(OUT,'wb')); print(len(X),'events',sum(len(e['rows']) for e in X),'rounds')
    K=L.H/'dk'; a=[];st=[[],[]]
    import glob
    D={}
    for f in K.glob('*.gz'): d=L.rd(f); D[d['event_name'],L.D(d['event_completed'])]=d
    for e in X:
        d=D.get((e['event'],e['end']))
        if not d: continue
        for p in d['dfs_points']:
            c=e['classic'].get(p['dg_id'])
            if c and p.get('hole_score_pts') is not None: a.append((c[0],p['hole_score_pts'])); st[0].append(c[1]); st[1].append((p.get('streak_pts') or 0)/3)
    a=np.array(a); d=a[:,0]-a[:,1]; print('check against DraftKings classic hole points:',len(a),'golfer-events, exact on %.1f%%, within 1 point on %.1f%%'%(100*(abs(d)<.01).mean(),100*(abs(d)<=1).mean())); print('streaks a golfer-event: real %.3f, our estimate %.3f'%(np.mean(st[1]),np.mean(st[0])))
