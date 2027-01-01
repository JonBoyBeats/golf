"""How do real DraftKings lineups differ from a simulated field with the same ownership? College and NBA contests, where every entry is on file (read only)."""
import csv,glob,re,sys,numpy as np
from pathlib import Path
from multiprocessing import Pool
B='/home/user/jonboybeats/br_rankings/analysis/'; QS=(.2,.1,.01,.001)
SLOT={'cbb':r'(?:^|\s)(?:UTIL|G|F)\s','nba':r'(?:^|\s)(?:UTIL|PG|SG|SF|PF|C|G|F)\s'}; norm=lambda s:re.sub(r'[^a-z]','',s.lower())
def slates(sp):
    o=[]
    for f in sorted(glob.glob(B+sp+'/dk/20*.csv')):
        d={}
        for r in csv.DictReader(open(f,encoding='utf-8-sig')):
            try: d[norm(r['name'])]=(float(r['salary']),float(r.get('fp') or r['fp_dk'] or 0),r.get('position') or '',float(r['actual_dk'] or 0))
            except (ValueError,KeyError): pass
        o.append((f,d))
    return o
def contest(a):
    sp,f,SL=a; L=[];own={};pts={}
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        if r.get('Player'): k=norm(r['Player']); own[k]=max(own.get(k,0),float(r['%Drafted'].strip('%') or 0)/100); pts[k]=float(r['FPTS'] or 0)
        if r.get('Lineup'): L.append((float(r['Points'] or 0),[norm(x) for x in re.split(SLOT[sp],r['Lineup'].strip()) if x.strip()],re.sub(r' \(.*','',r['EntryName'])))
    if len(L)<800: return None
    best=max(SL,key=lambda s:sum(k in s[1] and abs(s[1][k][3]-pts[k])<.6 for k in own if own[k]>.03)); d=best[1]; big=[k for k in own if own[k]>.03]; cov=np.mean([k in d and abs(d[k][3]-pts[k])<.6 for k in big])
    if cov<.8: return None
    names=sorted({k for _,l,_ in L for k in l}&set(d)); ix={k:i for i,k in enumerate(names)}; good=[(p,[ix[k] for k in l],u) for p,l,u in L if len(l)==8 and all(k in ix for k in l)]
    if len(good)<.85*len(L): return None
    R=np.array([x[1] for x in good]); P=np.array([pts.get(k,0.) for k in names]); return dict(sp=sp,f=Path(f).name,slate=Path(best[0]).name,R=R,pts=P,sal=np.array([d[k][0] for k in names]),proj=np.array([d[k][1] for k in names]),pos=[d[k][2] for k in names],user=[x[2] for x in good],n=len(L),keep=len(good)/len(L))
def load():
    J=[]
    for sp in ('cbb','nba'): S=slates(sp); J+=[(sp,f,S) for f in sorted(glob.glob(B+sp+'/dk/standings/*.csv'))]
    with Pool(4) as q: return [x for x in q.map(contest,J,chunksize=8) if x]
if __name__=='__main__':
    import pickle; X=load(); pickle.dump(X,open(sys.argv[1],'wb'))
    for sp in ('cbb','nba'):
        Y=[x for x in X if x['sp']==sp]; print(sp,len(Y),'contests of 800+ entries on',len({x['slate'] for x in Y}),'slates, entries',sum(x['n'] for x in Y),'kept',np.mean([x['keep'] for x in Y]).round(3) if Y else '')
        if not Y: continue
        q=lambda v:np.percentile(v,[1,5,10,25,50,75,90]); print('  salary spent, percentiles 1 5 10 25 50 75 90:',np.mean([q(x['sal'][x['R']].sum(1)) for x in Y],0).round(0))
        dup=[]
        for x in Y: u,c=np.unique(np.sort(x['R'],1),axis=0,return_counts=True); dup.append((c[c>1].sum()/len(x['R']),c.max()))
        print('  entries sharing a lineup with another entry, avg',np.mean([a for a,_ in dup]).round(3),'most copies median',np.median([b for _,b in dup]))
