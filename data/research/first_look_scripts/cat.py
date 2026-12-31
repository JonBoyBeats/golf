import openpyxl,glob,os,pickle,re,statistics as st,collections
from ld2 import nm
from an_rk import rk,sp
O=pickle.load(open('out.pkl','rb')); B='/home/user/golf/data/betsperts/2026/'
F=collections.defaultdict(list)
for d in sorted(os.listdir(B)):
    if not os.path.isdir(B+d): continue
    e=d.split('_')[1]; act=O[e]['act']; base=e!='RBC Heritage'
    p=[q for q in glob.glob(B+d+'/*') if ('Base' in q if base else 'Adjusted' in q)][0]
    for s in openpyxl.load_workbook(p,data_only=True):
        R=list(s.iter_rows(values_only=True)); i=next((i for i,r in enumerate(R[:6]) if r and str(r[0]).lower()=='playername'),None)
        if i is None: continue
        for c in range(5,25):
            if c>=len(R[i]) or not R[i][c] or '%' not in str(R[i][c]) or 'Round' not in str(R[i][c]): continue
            st_=re.split(r'\s*\n|\s{2,}',str(R[i][c]).strip())[0].strip()
            x={nm(r[0]):r[c] for r in R[i+1:] if r[0] and isinstance(r[c],(int,float))}
            ks=[k for k in x if k in act]
            if len(ks)<40: continue
            q=sp([x[k] for k in ks],[act[k] for k in ks]); F[st_].append((e,-q if base else q))
rows=[]
for k,l in F.items():
    by=collections.defaultdict(list); [by[e].append(q) for e,q in l]; m=[st.mean(z) for z in by.values()]
    rows.append((len(by),round(st.mean(m),2),k,len(l),[round(z,2) for z in m]))
for r in sorted(rows,key=lambda r:(-(r[0]>=3),-r[1])): 
    if r[0]>=2: print(r)
# disagreement controlling for tier
for lab,lo,hi in (('mid 30-70',30,70),('top 70+',70,101)):
    a=[];b=[]
    for o in O.values():
        g=[k for k in o['ks'] if lo<=o['av'][k]<hi]; m=st.median(o['dis'][k] for k in g)
        er=lambda f:st.mean(abs(o['ap'][k]-o['av'][k]) for k in g if f(o['dis'][k]))
        a.append(er(lambda q:q<=m)); b.append(er(lambda q:q>m))
    print(lab,'mean miss: agree',round(st.mean(a),1),'disagree',round(st.mean(b),1),'events disagree worse',sum(y>x for x,y in zip(a,b)))
# best-expert-high vs avg: golfers only 1-2 experts love
