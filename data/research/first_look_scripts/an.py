import pickle,statistics as st,random
from ld2 import nm
D=pickle.load(open('five.pkl','rb')); v=pickle.load(open('c.pkl','rb'))[1]
num=lambda x:isinstance(x,(int,float))
import openpyxl
b=openpyxl.load_workbook('/home/user/golf/data/betsperts/2026/260416_RBC Heritage_Harbour Town/RBC Heritage Results.xlsx',data_only=True); R=list(b.active.iter_rows(values_only=True)); h=[str(c) for c in R[0]]
EX=['Main','Ron','Mayo','Noonan','Andy']; M={}
for e,x in D.items():
    src=x.get('base') or x['adj']; M[e]={m:{k:q['tot'] for k,q in src[m].items()} for m in EX if src.get(m)}
M['RBC Heritage']['Ron']={nm(r[0]):float(r[h.index('BS - Ron')]) for r in R[1:] if r[0] and r[h.index('BS - Ron')] is not None}
M['Byron Nelson']['Ron']={nm(r[0]):r[13] for r in v['Betsperts Tracking'][1:] if r[0] and num(r[13])}
def rk(a):
    o=sorted(range(len(a)),key=lambda i:a[i]); r=[0]*len(a); i=0
    while i<len(a):
        j=i
        while j+1<len(a) and a[o[j+1]]==a[o[i]]: j+=1
        for t in range(i,j+1): r[o[t]]=(i+j)/2
        i=j+1
    return r
sp=lambda x,y: st.correlation(rk(x),rk(y)) if len(x)>4 else float('nan')
OUT={}
for e,x in D.items():
    res=x['res']; sg={k:q['SG:TOT'] for k,q in res.items() if num(q['SG:TOT'])}
    isrank=min(sg.values())>0.9 and max(sg.values())>20
    act={k:(-s if isrank else s) for k,s in sg.items()}   # higher=better
    ks=[k for k in act if all(k in M[e][m] for m in EX)]
    # percentile avg of experts (within common golfers)
    pr={m:dict(zip(ks,[r/(len(ks)-1)*100 for r in rk([M[e][m][k] for k in ks])])) for m in EX}
    av={k:st.mean(pr[m][k] for m in EX) for k in ks}; dis={k:st.pstdev([pr[m][k] for m in EX]) for k in ks}
    a=[act[k] for k in ks]
    print(f"\n{e}: n={len(ks)} ranks={isrank}  avg5={sp([av[k] for k in ks],a):.2f} | "+' '.join(f"{m} {sp([M[e][m][k] for k in ks],a):.2f}" for m in EX))
    print('  pairwise expert agreement',round(st.mean(sp([M[e][p][k] for k in ks],[M[e][q][k] for k in ks]) for i,p in enumerate(EX) for q in EX[i+1:]),2))
    if x.get('adj') and x.get('base') and e!='Cadillac':
        for m in EX:
            A=x['adj'].get(m)
            if A:
                kk=[k for k in ks if k in A]; print('   adj vs published',m,len(kk),f"{sp([A[k]['tot'] for k in kk],[act[k] for k in kk]):.2f} vs {sp([M[e][m][k] for k in kk],[act[k] for k in kk]):.2f}",end=';')
        print()
    ap=dict(zip(ks,[r/(len(ks)-1)*100 for r in rk(a)]))
    OUT[e]=dict(ks=ks,av=av,dis=dis,ap=ap,pr=pr,act=act,rounds={k:res[k]['Rounds'] for k in ks},sal={k:(x.get('base') or x['adj'])['Main'][k]['sal'] for k in ks})
pickle.dump(OUT,open('out.pkl','wb'))
print('\nMEAN over 5: avg5',round(st.mean(sp([o['av'][k] for k in o['ks']],[o['act'][k] for k in o['ks']]) for o in OUT.values()),3),{m:round(st.mean(sp([o['pr'][m][k] for k in o['ks']],[o['act'][k] for k in o['ks']]) for o in OUT.values()),3) for m in EX})
print('\nby expert tier (rank quartile): mean actual percentile, share finishing top quarter')
for lab,lo,hi in (('top 10%',90,101),('75-90',75,90),('50-75',50,75),('25-50',25,50),('bottom 25%',-1,25)):
    row=[];sh=[];n=0;within=[]
    for e,o in OUT.items():
        s=dict(zip(o['ks'],[r/(len(o['ks'])-1)*100 for r in rk([o['av'][k] for k in o['ks']])])); g=[k for k in o['ks'] if lo<=s[k]<hi]; n+=len(g)
        row.append(st.mean(o['ap'][k] for k in g)); sh.append(st.mean(o['ap'][k]>=75 for k in g)); within.append(sp([o['av'][k] for k in g],[o['act'][k] for k in g]))
    print(lab,n,'actual pct',round(st.mean(row)),[round(x) for x in row],'top-quarter rate',round(st.mean(sh),2),'order within tier',round(st.mean(within),2))
print('\nsplit by expert disagreement (within event median)')
for lab,f in (('agree',lambda d,m:d<=m),('disagree',lambda d,m:d>m)):
    rr=[];er=[]
    for o in OUT.values():
        m=st.median(o['dis'].values()); g=[k for k in o['ks'] if f(o['dis'][k],m)]; rr.append(sp([o['av'][k] for k in g],[o['act'][k] for k in g]))
    print(lab,[round(x,2) for x in rr],round(st.mean(rr),2))
print('disagreement by tier',[ (l,round(st.mean(st.mean(o['dis'][k] for k in o['ks'] if lo<=o['av'][k]<hi) for o in OUT.values()),1)) for l,lo,hi in (('av80+',80,101),('60-80',60,80),('40-60',40,60),('<40',0,40))])
