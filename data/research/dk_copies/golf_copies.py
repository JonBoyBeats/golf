"""Expected copies of our golf lineups, and whether dodging them pays. 2020 to 2024, flagship payouts split between copies. Payouts are made up; contest sizes 5,000, 20,000 and 60,000."""
import sys,pickle; sys.path[:0]=['/home/user/golf/data/research/dk_cut','/home/user/golf/data/research/dk_fill']
import cut as C,fill as W,density as D,predict as PR,numpy as np
from multiprocessing import Pool
GF=C.G; band=lambda s:np.searchsorted(GF.E,s,'right')-1; NS=(5000,20000,60000); LOW=PR.fit(PR.C,'plain'); HIGH=PR.fit(PR.A,'plain'); PAY={N:np.r_[0,np.cumsum(C.PF.curve(N))] for N in NS}
def copies(lp,N,b): return np.exp(np.clip(b[0]+b[1]*np.clip(np.log(N)+lp,-16,8),-20,6))
def pay(f,m,N):                                            # finish f (field of 10,000), m others with the same lineup: everyone shares the places they fill
    c=PAY[N]; a=f*N; z=np.minimum(a+np.maximum(N*1e-4,1),N); mid=(a+z)/2; lo=np.minimum(mid,N-1); hi=np.minimum(lo+1+m,N); k=np.arange(N+1); return (np.interp(hi,k,c)-np.interp(lo,k,c))/(hi-lo)
def solo(f,N): return pay(f,0*f,N)
RULES={'as locked':lambda d:d['o'],'skip most-copied 25%':lambda d:d['o'][d['r'][d['o']]<.75],'skip most-copied 50%':lambda d:d['o'][d['r'][d['o']]<.5],'skip most-copied 75%':lambda d:d['o'][d['r'][d['o']]<.25],'nudge: rank less a little for copies':lambda d:d['n1'],'nudge: rank less more for copies':lambda d:d['n2'],'leave $200+ unspent':lambda d:d['o'][d['left'][d['o']]>=200],'leave $500+ unspent':lambda d:d['o'][d['left'][d['o']]>=500]}
def one(a):
    x,o=a; n=len(o['sal']); g=o['own']*np.exp(np.random.default_rng((x['i'],2)).normal(0,.3,n)); g*=6/g.sum(); m=(g*o['sal']).sum(); gg,u,z,miss=D.fit(g,o['sal'],6,lambda s:band(s),GF.spend_for(m),it=45)
    v=W.rk(x['proj'])+W.rk(x['c6']); od=np.argsort(-v)[:5000]; L=x['L'][od].astype(int); f=x['fin'][od]; sal=o['sal'][L].sum(1); lp=gg[L].sum(1)+u[band(sal)]-z; r=np.arange(5000); rc=np.empty(5000); rc[np.argsort(lp)]=np.arange(5000)/5000; top=lp[:500]; rr=np.searchsorted(np.sort(top),lp)/500; s=-v[od]; zc=(lp-lp[:500].mean())/lp[:500].std(); base=(v[od]-v[od][:500].mean())/v[od][:500].std()
    d=dict(o=r,r=rr,left=50000-sal,n1=np.argsort(-(base-.5*zc)),n2=np.argsort(-(base-1.*zc))); out=[]
    for k,fn in RULES.items():
        t=np.array(W.TEN['3+ different, 50% max'](L,fn(d),None)); q=[(f[t]<=.1).mean(),(f[t]<=.01).mean(),(f[t]<=.1).any()]
        for N in NS: q+=[solo(f[t],N).mean(),pay(f[t],copies(lp[t],N,LOW),N).mean(),pay(f[t],copies(lp[t],N,HIGH),N).mean(),copies(lp[t],N,LOW).mean(),copies(lp[t],N,HIGH).mean()]
        out.append(q)
    b=np.searchsorted([.25,.5,.75],rr[:500]); N=20000; w=[[solo(f[:500][b==j],N).mean(),pay(f[:500][b==j],copies(top[b==j],N,LOW),N).mean(),pay(f[:500][b==j],copies(top[b==j],N,HIGH),N).mean(),copies(top[b==j],N,LOW).mean(),copies(top[b==j],N,HIGH).mean(),(f[:500][b==j]<=.1).mean(),(f[:500][b==j]<=.01).mean(),o['proj'][L[:500][b==j]].sum(1).mean(),o['own'][L[:500][b==j]].sum(1).mean()*100,d['left'][:500][b==j].mean()] for j in range(4)]
    return np.array(out),np.array(w),miss,x['i']
if __name__=='__main__':
    X=pickle.load(open(PR.SP+'banks.pkl','rb')); O=C.B.slates()
    with Pool(4) as q: R=q.map(one,[(x,O[x['i']]) for x in X],chunksize=2)
    pickle.dump([(r[0],r[1],r[3]) for r in R],open(PR.SP+'golfcopies.pkl','wb')); A=np.array([r[0] for r in R]); B=np.array([r[1] for r in R]); i=np.array([r[3] for r in R]); rng=np.random.default_rng(0); I=rng.integers(0,len(A),(3000,len(A))); ci=lambda d,f=1:f'{f*d.mean():+.2f} [{f*np.percentile(d[I].mean(1),5):+.2f}, {f*np.percentile(d[I].mean(1),95):+.2f}]'
    print(len(A),'slates, worst ownership miss %.3f'%max(r[2] for r in R)); print('\nOUR TOP 500, by how copied they look (20,000-entry flagship)\n'+f'{"":14}{"others: low, high":>20}{"pays alone":>12}{"split, low":>12}{"split, high":>12}{"top 10%":>9}{"top 1%":>8}{"proj":>8}{"own":>6}{"unspent":>9}')
    for j,n in enumerate(('least 1/4','2nd','3rd','most 1/4')): m=B[:,j].mean(0); print(f'{n:14}{m[3]:10.1f}{m[4]:10.1f}{m[0]:12.2f}{m[1]:12.2f}{m[2]:12.2f}{m[5]:9.1%}{m[6]:8.2%}{m[7]:8.1f}{m[8]:6.0f}{m[9]:9.0f}')
    for h,mk in (('try',i%2==0),('confirm',i%2==1)):
        print(f'\nTHE TEN, {h}: per $1 entered'+f'\n{"":38}{"top 10%":>8}{"top 1%":>8}{"weeks":>7}'+''.join(f'{f"{N:,}: alone/low/high (others)":>40}' for N in NS))
        for k,n in enumerate(RULES): m=A[mk,k].mean(0); print(f'{n:38}{m[0]:8.1%}{m[1]:8.2%}{m[2]:7.0%}'+''.join(f'{m[3+5*t]:14.2f}{m[4+5*t]:6.2f}{m[5+5*t]:6.2f} ({m[6+5*t]:4.1f},{m[7+5*t]:5.1f})' for t in range(3)))
    print('\nboth halves, minus as locked: top 10% points | split payout per $1, high copies, at each size')
    for k,n in enumerate(RULES):
        if k: print(f'  {n:38}{ci(A[:,k,0]-A[:,0,0],100):24}| '+' | '.join(ci(A[:,k,5+5*t]-A[:,0,5+5*t]) for t in range(3)))
