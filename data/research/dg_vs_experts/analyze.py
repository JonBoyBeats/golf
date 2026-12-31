"""Do the five Betsperts experts add anything to Data Golf's pre-event prediction? Run: python3 analyze.py"""
import json,csv,re,unicodedata
from pathlib import Path
import numpy as np, openpyxl
rng=np.random.default_rng(1)
B=Path(__file__).resolve().parents[2]; DG=B/'datagolf'; BP=B/'betsperts/2026'
EV=['260416_RBC Heritage','260430_Cadillac','260507_Truist','260514_PGA Champ','260521_Byron Nelson']
EX=['Main','Ron','Mayo','Noonan','Andy']
def nm(s):
    s=unicodedata.normalize('NFKD',str(s).replace('ø','o').replace('Ø','O')).encode('ascii','ignore').decode().lower()
    if ',' in s: a,b=s.split(',',1); s=b+' '+a
    return ' '.join(re.sub(r'[^a-z ]','',s.replace('-',' ')).split())
ALIAS={'kris ventura':'kristoffer ventura','travis smyth':'trav smyth'}
def num(x):
    try: return float(x)
    except (TypeError,ValueError): return None
def model(ws):
    R=[list(r) for r in ws.iter_rows(values_only=True)]
    i=next((i for i,r in enumerate(R[:6]) if r and str(r[0]).lower()=='playername'),None)
    return {} if i is None else {ALIAS.get(nm(r[0]),nm(r[0])):num(r[2]) for r in R[i+1:] if r[0] and num(r[2]) is not None}
def experts(e):
    d=next(BP.glob(e+'*')); k='Adjusted' if 'RBC' in e else 'Base'   # RBC: only adjusted saved
    wb=openpyxl.load_workbook(next(d.glob(f'*Models_Betsperts_{k}.xlsx')),data_only=True)
    M={s.title.split('- ')[-1]:model(s) for s in wb if 'Recent' not in s.title}
    M={m:M.get(m,{}) for m in EX}
    if 'RBC' in e:
        R=list(openpyxl.load_workbook(d/'RBC Heritage Results.xlsx',data_only=True).active.iter_rows(values_only=True)); j=[str(c) for c in R[0]].index('BS - Ron')
        M['Ron']={nm(r[0]):num(r[j]) for r in R[1:] if r[0] and num(r[j]) is not None}
    if 'Byron' in e: M['Ron']={ALIAS.get(r['player'],r['player']):float(r['ron_model_score']) for r in csv.DictReader(open(d/'Byron Nelson Ron model from Google Sheet.csv'))}
    return M
lg=lambda p:np.log(np.clip(p,.001,.999)/(1-np.clip(p,.001,.999)))
z=lambda a:(a-a.mean())/a.std()
def rk(a):
    a=np.asarray(a); u,i,c=np.unique(a,return_inverse=True,return_counts=True); return (np.cumsum(c)-(c-1)/2)[i]
sp=lambda x,y:np.corrcoef(rk(x),rk(y))[0,1]
def load(e):
    P=json.load(open(DG/f'predictions/{e}.json')); R={s['dg_id']:s for s in json.load(open(DG/f'rounds/{e}.json'))['scores']}
    fit={x['dg_id']:x for x in P['baseline_history_fit']}; M=experts(e); rows=[]; miss=[]
    names={nm(x['player_name']) for x in P['baseline']}
    print(e,'expert names not in Data Golf:',sorted(set().union(*M.values())-names))
    sk=lambda x:lg(x['top_20'])
    for x in P['baseline']:
        n=nm(x['player_name']); s=R.get(x['dg_id'])
        if s is None or any(n not in M[m] for m in EX): miss.append(n); continue
        r=[s[f'round_{i}']['sg_total'] if f'round_{i}' in s else None for i in range(1,5)]
        if r[1] is None: miss.append(n+'(WD)'); continue
        t=re.sub('T','',s['fin_text']); fin=int(t) if t.isdigit() else 999
        rows.append(dict(n=n,base=sk(x),fit=sk(fit[x['dg_id']]),p20b=x['top_20'],p20=fit[x['dg_id']]['top_20'],pc=fit[x['dg_id']]['make_cut'],r=r,cut=r[3] is not None,t20=fin<=20,**{m:M[m][n] for m in EX}))
    o={k:np.array([q[k] for q in rows]) for k in rows[0] if k!='r'}
    # weekend rounds are measured against a stronger field after a cut; add back how much better the survivors were using a quarter of their R1-2 average
    r12=np.array([(q['r'][0]+q['r'][1])/2 for q in rows]); wk=np.array([np.nan if q['r'][3] is None else (q['r'][2]+q['r'][3])/2 for q in rows])
    adj=0 if o['cut'].all() else .25*r12[o['cut']].mean()
    o['sg']=np.where(o['cut'],(r12+np.nan_to_num(wk)+adj)/2,r12); o['r12']=r12
    o['ex']=np.mean([z(o[m]) for m in EX],0); o['ex']=z(o['ex']); o['zb']=z(o['base']); o['zf']=z(o['fit'])
    o['pct']=(rk(o['fit'])-1)/(len(rows)-1)
    print('   used',len(rows),'dropped',miss); return o
def ols(D,dg,mask=None,y='sg',add='ex'):
    X=[];Y=[]
    for o in D:
        m=np.ones(len(o['sg']),bool) if mask is None else mask(o)
        if m.sum()<4: continue
        A=np.c_[o[dg][m],o[add][m]]; X.append(A-A.mean(0)); Y.append(o[y][m]-o[y][m].mean())
    return np.linalg.lstsq(np.vstack(X),np.concatenate(Y),rcond=None)[0]
def boot(D,f,n=1000):
    out=[]
    for _ in range(n):
        d=[]
        for o in D:
            i=rng.integers(0,len(o['sg']),len(o['sg'])); d.append({k:v[i] for k,v in o.items()})
        out.append(f(d))
    return np.percentile(np.array(out),[5,95],axis=0)
ll=lambda p,y:-np.mean(y*np.log(p)+(1-y)*np.log(1-p))
def fitoff(off,X,y):            # logistic regression with Data Golf's odds as the starting point
    X=np.c_[np.ones(len(y)),X]; b=np.zeros(X.shape[1])
    for _ in range(50):
        p=1/(1+np.exp(-(off+X@b))); b+=np.linalg.solve(X.T@(X*(p*(1-p))[:,None])+1e-6*np.eye(len(b)),X.T@(y-p))
    return b
if __name__=='__main__':
    D=[load(e) for e in EV]
    print('\n1. rank correlation with strokes gained'); 
    for lab,k in [('DG baseline','zb'),('DG history+fit','zf'),('Expert avg','ex')]+[(m,m) for m in EX]:
        v=[sp(o[k],o['sg']) for o in D]; print(f'{lab:16}',np.round(v,2),round(np.mean(v),3))
    print('expert avg vs DG fit agreement',np.round([sp(o['ex'],o['zf']) for o in D],2))
    print('\n2. blend: rank corr, share of weight on experts (fixed, not tuned)')
    for w in (0,.25,.5,.75,1):
        v=[sp((1-w)*o['zf']+w*o['ex'],o['sg']) for o in D]; print(w,np.round(v,2),round(np.mean(v),3))
    lo=boot(D,lambda d:np.mean([sp(.5*o['zf']+.5*o['ex'],o['sg'])-sp(o['zf'],o['sg']) for o in d])); print('50/50 minus DG, 90% range',np.round(lo,3))
    print('\n3. SG per round: DG = per unit of log-odds of a top 20; experts = per 1 SD, holding DG fixed (90% range)')
    T=[('all',lambda o:o['pct']>=0),('top quarter',lambda o:o['pct']>=.75),('2nd quarter',lambda o:(o['pct']>=.5)&(o['pct']<.75)),('3rd quarter',lambda o:(o['pct']>=.25)&(o['pct']<.5)),('bottom quarter',lambda o:o['pct']<.25),('middle half',lambda o:(o['pct']>=.25)&(o['pct']<.75))]
    for y in ('sg','r12'):
        for dg in ('zb','zf'):
            for lab,m in T:
                f=lambda d:ols(d,dg,m,y); c=f(D); lo,hi=boot(D,f); pe=[round(float(ols([o],dg,m,y)[1]),2) for o in D]
                print(f'{y:4}{dg} {lab:15} n={sum(int(m(o).sum()) for o in D):4} DG {c[0]:+.2f} [{lo[0]:+.2f},{hi[0]:+.2f}]  experts {c[1]:+.2f} [{lo[1]:+.2f},{hi[1]:+.2f}] by event {pe}')
    print('\n4. rank corr inside tier (mean over events): DG, experts')
    for lab,m in T: print(lab,*[round(np.mean([sp(o[k][m(o)],o['sg'][m(o)]) for o in D]),2) for k in ('zf','ex')])
    print('\n5. log loss, weights learned on the other events'); 
    for lab,p,y,evs in (('top 20','p20','t20',[0,1,2,3,4]),('made cut','pc','cut',[3,4])):
        for i in evs:
            tr=[D[j] for j in evs if j!=i]; o=D[i]; cc=lambda k:np.concatenate([q[k] for q in tr])
            resid=lambda q:q['ex']-np.polyval(np.polyfit(q['zf'],q['ex'],1),q['zf'])   # part of expert view not already in DG
            b=fitoff(lg(cc(p)),np.concatenate([resid(q) for q in tr]),cc(y).astype(float)); q=1/(1+np.exp(-(lg(o[p])+b[1]*resid(o))))
            a=ll(np.clip(o[p],.001,.999),o[y]); print(f'{lab:9}{EV[i]:22} DG {a:.4f}  DG+experts {ll(q,o[y]):.4f}  gain {a-ll(q,o[y]):+.4f}  weight {b[1]:+.2f}')
    print('\n6. DG middle half, split by whether experts like the golfer more than DG does')
    for lab,g in (('experts higher',1),('experts lower',-1)):
        r=[];t=[];ex=[];n=0
        for o in D:
            m=(o['pct']>=.25)&(o['pct']<.75); d=(rk(o['ex'])-rk(o['zf']))[m]*g; k=d>np.quantile(d,2/3); r.append(o['sg'][m][k].mean()); t.append(o['t20'][m][k].mean()); ex.append(o['p20'][m][k].mean()); n+=k.sum()
        print(lab,n,'SG',np.round(r,2),round(np.mean(r),2),'top20',round(np.mean(t),3),'DG expected',round(np.mean(ex),3))
