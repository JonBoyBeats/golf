"""Does the sim sort better with more simulated tournaments? Keep 2,000 of 30,000, tuning slates."""
import cut as C,numpy as np,os
from multiprocessing import Pool
S=C.S; NN=(1000,3000,9000)
def one(a):
    i,o,N=a; g,L,t,F,fin=C.setup(i,o,N); n=len(o['sal']); H=C.inc(L,n).T; HF=C.inc(F,n).T; acc=np.zeros((len(C.LV),len(L)),np.float32); mean=np.zeros(len(L)); V=[o['proj'][L].sum(1)]; nm=['projection']; rng=np.random.default_rng((i,55)); half=[]
    for b in range(9):
        P=S.points(o,1000,rng)[0].astype(np.float32); ln=np.quantile(P@HF,C.LV,axis=1).astype(np.float32); c=P@H; mean+=c.mean(0)
        x=np.array([(c>v[:,None]).sum(0) for v in ln],np.float32); acc+=x; half.append(x[1])
        if (b+1)*1000 in NN: V+=[acc[1]/1e6+0,acc[4].copy(),C.STEP@acc]; nm+=[f'{(b+1)*1000:,} sims: {z}' for z in('top 10%','top 1%','payout')]
    V.append(mean); nm.append('sim average points'); tie=1e-9*C.rk(V[0]); out=[]
    for v in V:
        od=np.argsort(-(np.asarray(v,float)+tie)); out.append([(fin[od[:k]]<=q).mean() for k in (2000,100) for q in (.01,.1)]+[g[L[od[:2000]]].sum(1).mean()*100,o['proj'][L[od[:2000]]].sum(1).mean()-V[0].mean(),np.sort(o['sal'][L[od[:2000]]].sum(1)).mean()])
    return nm,out,[(fin<=.01).mean(),(fin<=.1).mean()],np.corrcoef(half[0],half[1])[0,1]
if __name__=='__main__':
    O=C.B.slates(); J=[(i,o,30000) for i,o in enumerate(O) if i%2==0][::int(os.environ.get('EVERY',3))]
    with Pool(4) as q: X=q.map(one,J,chunksize=1)
    A=np.array([x[1] for x in X]).mean(0); b=np.mean([x[2] for x in X],0); print(len(X),'slates. bank top 1%% %.2f%%, top 10%% %.1f%%. Two separate 1,000-tournament runs agree on a lineup\'s top 10%% chance: %.2f'%(100*b[0],100*b[1],np.mean([x[3] for x in X]))); print(f'{"ranked by":28} keep 2,000: top 1%, top 10% | keep 100: top 1%, top 10% | total ownership  projection vs bank  salary')
    for r,a in zip(X[0][0],A): print(f'{r:28}{a[0]:12.2%}{a[1]:8.1%}{a[2]:16.2%}{a[3]:8.1%}{a[4]:14.0f}{a[5]:+16.1f}{a[6]:14.0f}')
