import re,json,math,random,statistics as st
s=open('dg/a_predictions-archive.html',encoding='utf8',errors='ignore').read()
i=s.index("page_data = JSON.parse('")+24; raw=s[i:s.index("')",i)]
try: d=json.loads(raw)
except Exception: d=json.loads(raw.encode().decode('unicode_escape'))
E={k:v for k,v in d.items() if isinstance(v,dict) and 'baseline' in v}
def pos(t):
    m=re.match(r'T?(\d+)$',str(t)); return int(m.group(1)) if m else None
ll=lambda p,y:-math.log(max(1e-6,p if y else 1-p))
ev=[];big=[];cal=[];same=0;tot=0
for k,v in E.items():
    B={r['player_name']:r for r in v['baseline']};C={r['player_name']:r for r in v['with_course_adjustments']}
    com=[n for n in B if n in C and str(B[n]['fin_text']) not in ('WD','DQ','None','')]
    tot+=len(B); same+=len([n for n in B if n in C])
    if not com: continue
    dd=[]
    for n in com:
        p=pos(B[n]['fin_text']); y=1 if p and p<=20 else 0
        a,b=B[n]['top_20'],C[n]['top_20']
        if a is None or b is None or a!=a or b!=b: continue
        x=ll(a,y)-ll(b,y); dd.append(x); cal.append((b,y,a)); big.append((abs(b-a),b-a,y-a,x,k))
    if dd: ev.append(st.mean(dd))
print('events',len(ev),'golfers',len(cal),'in both previews',same,'of',tot)
random.seed(2); bs=sorted(st.mean(random.choices(ev,k=len(ev))) for _ in range(3000))
print('log-loss gain from course adj (top20): mean',round(st.mean(ev),5),'90%CI',round(bs[150],5),round(bs[2850],5),'events better',sum(x>0 for x in ev))
for lo,hi in ((0,.35),(.35,.45),(.45,.55),(.55,.65),(.65,1)):
    g=[c for c in cal if lo<=c[0]<hi]
    if g: print('pred top20',lo,hi,'n',len(g),'pred',round(st.mean(c[0] for c in g),3),'actual',round(st.mean(c[1] for c in g),3))
big.sort(key=lambda q:-q[0]); n=len(big)//5
g=big[:n]; up=[q for q in g if q[1]>0]; dn=[q for q in g if q[1]<0]
print('biggest-fifth moves n',n,'min move',round(g[-1][0],3),'UP n',len(up),'actual minus baseline',round(st.mean(q[2] for q in up),3),'move',round(st.mean(q[1] for q in up),3),'| DOWN n',len(dn),round(st.mean(q[2] for q in dn),3),round(st.mean(q[1] for q in dn),3))
print('avg move',round(st.mean(q[0] for q in big),3))
