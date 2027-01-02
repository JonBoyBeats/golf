"""The locked process, start to finish. Default = rehearsal on 2020 to 2024. 2025 and 2026 open only with --open-exam, once, after Jon's go."""
import sys; sys.path[:0]=['/home/user/golf/data/research/dk_cut','/home/user/golf/data/research/dk_fill']
import cut as C,fill as W,numpy as np
from multiprocessing import Pool
Q=C.B.Q; S=C.S; PLAN=('3+ different, 50% max',30,200,500)
def one(a):
    i,o=a; g,L,t,F,fin=C.setup(i,o,30000); x=dict(i=i,L=L,fin=fin,proj=o['proj'][L].sum(1),c6=np.log(np.clip(o['pc'],.02,1))[L].sum(1)); od=np.argsort(-(W.rk(x['proj'])+W.rk(x['c6'])))[:5000]; r=lambda f:[(f<=.1).mean(),(f<=.01).mean()]
    ten=fin[np.array(W.TEN[PLAN[0]](L,od,None))]; p=np.mean([W.plan(x,od,np.random.default_rng((i,9,s)),*PLAN) for s in range(8)],0); return r(fin)+r(fin[od[:2000]])+r(ten)+[(ten<=.1).any(),(ten<=.01).any()]+list(p[1:])
def health(a): i,o=a; L,t,F,_=C.setup(i,o,30000)[1:]; return len(L),len(np.unique(C.key(L))),len(F),o['event'],o['year'],int(o['sal'].max())      # sizes only, no results
if __name__=='__main__':
    if '--health' in sys.argv:
        O=S.load(); S.proj(O); J=[(i,o) for i,o in enumerate(O) if o['year']>=2025]
        with Pool(4) as q: Q.soften(O,q.map(Q.prep,[(o,i) for i,o in enumerate(O)],chunksize=3)); H=q.map(health,J,chunksize=1)
        print(len(H),'slates from 2025 and 2026 build; smallest bank',min(h[0] for h in H),'smallest field',min(h[2] for h in H),'| short banks',[h[3:]+h[:1] for h in H if h[1]<30000]); sys.exit()
    op='--open-exam' in sys.argv; O=S.load(); S.proj(O); J=[(i,o) for i,o in enumerate(O) if (o['year']>=2025)==op]
    with Pool(4) as q: Q.soften(O,q.map(Q.prep,[(o,i) for i,o in enumerate(O)],chunksize=3)) if op else None; Z=q.map(one,J if op else list(enumerate(C.B.slates())),chunksize=2)
    A=np.array(Z); np.save('raw_%s.npy'%('exam' if op else 'rehearsal'),A); n=len(A); rng=np.random.default_rng(0); ci=lambda d:(lambda b:f'{100*d.mean():.2f}% [{100*np.percentile(b,5):.2f}, {100*np.percentile(b,95):.2f}]')(d[rng.integers(0,n,(4000,n))].mean(1)); print(n,'slates,','THE EXAM, 2025 and 2026' if op else 'rehearsal, 2020 to 2024')
    print('A. kept 2,000 minus bank, top 10%:',ci(A[:,2]-A[:,0]),'| top 1%:',ci(A[:,3]-A[:,1]),'| bank',ci(A[:,0]),'kept',ci(A[:,2])); print('B, C. money in top 10%:',ci(A[:,8]),'| top 1%:',ci(A[:,9]),'| top 20%:',ci(A[:,13])); print('the ten: top 10%',ci(A[:,4]),'| top 1%',ci(A[:,5]),'| weeks with a top 10%',ci(A[:,6]),'| weeks with a top 1%',ci(A[:,7])); print('whole week: weeks with a top 1%',ci(A[:,11]),'| golfers %.0f | return (noisy)'%A[:,12].mean(),ci(A[:,10]))
    if not op: d=A[:,8]; b=d[rng.integers(0,n,(4000,49))]; print('if the exam years are like these, chance of passing B with 49 slates: %.0f%%, C: %.0f%%'%(100*np.mean([np.percentile(z[rng.integers(0,49,(300,49))].mean(1),5)>.1 for z in b[:800]]),100*(b.mean(1)>=.118).mean()))
