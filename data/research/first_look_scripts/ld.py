import glob,os,csv,openpyxl,pickle,unicodedata,re
B='/home/user/golf/data/betsperts/2026/'
def nm(s):
    s=unicodedata.normalize('NFKD',str(s)).encode('ascii','ignore').decode().lower(); s=re.sub(r'[^a-z ]','',s.replace('-',' ')); return ' '.join(s.split())
def fl(x):
    try: return float(x)
    except: return None
def rows(p):
    if p.endswith('.csv'): return {'csv':list(csv.reader(open(p,encoding='utf-8-sig')))}
    b=openpyxl.load_workbook(p,data_only=True); return {s.title:[list(r) for r in s.iter_rows(values_only=True)] for s in b}
def model(R):
    i=next((i for i,r in enumerate(R[:6]) if r and str(r[0]).lower()=='playername'),None)
    if i is None: return None
    out={}
    for r in R[i+1:]:
        if r[0] and str(r[0])!='None':
            if fl(r[2]) is not None: out[nm(r[0])]=dict(rank=fl(r[1]),tot=fl(r[2]),sal=fl(r[3]),cats=[fl(x) for x in r[5:25]])
    return out
D={}
for d in sorted(os.listdir(B)):
    if not os.path.isdir(B+d): continue
    e=d.split('_')[1]; D[e]={}
    for p in sorted(glob.glob(B+d+'/*')):
        f=os.path.basename(p)
        if p.endswith(('.docx','.md')) : continue
        T=rows(p)
        if 'Models' in f: D[e]['adj' if 'Adjusted' in f else 'base']={k.split('- ')[-1]:model(R) for k,R in T.items() if 'Recent' not in k}
        elif 'main model' in f:
            D[e]['mainpub']=model(T['Main Model (ranks)'])
        elif 'SG Results' in f or 'Strokes Gained' in f:
            R=list(T.values())[0]; h=[str(c) for c in R[0]]
            D[e]['res']={nm(r[0]):dict(zip(h[3:],[fl(x) for x in r[3:]])) for r in R[1:] if r[0]}
        elif 'Categories' in f: D[e]['cat']=T
pickle.dump(D,open('five.pkl','wb'))
for e,x in D.items():
    r=x['res']; v=[q['SG:TOT'] for q in r.values() if q['SG:TOT'] is not None]
    print(e,'results n',len(r),'range',min(v),max(v),'integers?',all(a==int(a) for a in v),'rounds',sorted({q['Rounds'] for q in r.values() if q['Rounds']}))
    for k in ('base','adj'):
        if k in x:
            for m,q in x[k].items():
                print('  ',k,m,None if q is None else (len(q),'matched',len(set(q)&set(r)),'unmatched in res',sorted(set(r)-set(q))[:6]))
c,t=D['Cadillac'],D['Truist']
for m in c['adj']:
    a,b=c['adj'][m],t['adj'][m]
    if a and b: print('Cad adj == Truist adj',m,len(set(a)&set(b)),sum(a[k]['tot']==b[k]['tot'] for k in set(a)&set(b)),len(a))
