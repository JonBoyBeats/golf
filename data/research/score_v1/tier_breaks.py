"""Jon's fluid use: Data Golf shows a gap between two golfers. Does it matter whether JBB Score agrees? Locked version 1, nothing tuned. Majors out.
JBB here is 0-100 within the week's field. Agrees = Data Golf's pick is 40+ points higher on JBB; disagrees = 40+ lower; neutral = within 20."""
import numpy as np, locked as L
G=[(0,.1),(.1,.25),(.25,.5),(.5,1.)]; A=['agrees','neutral','disagrees']
def table(O,lo,hi):
    W=np.zeros((len(O),4,3,6))
    for e,r in enumerate(O):
        n=len(r['x']); j=100*np.argsort(np.argsort(r['raw'],kind='stable'),kind='stable')/(n-1); k=np.where((r['rank']>=lo)&(r['rank']<=hi)&~np.isnan(r['sg']))[0]; k=k[np.argsort(-r['x'][k],kind='stable')]
        p,q=np.triu_indices(len(k),1); p,q=k[p],k[q]; d=r['x'][p]-r['x'][q]; dj=j[p]-j[q]; s=r['sg'][p]-r['sg'][q]
        for g,(a,b) in enumerate(G):
            for c,m in enumerate((dj>=40,abs(dj)<=20,dj<=-40)):
                m=m&(d>=a)&(d<b); W[e,g,c]=[m.sum(),(s[m]>0).sum()+.5*(s[m]==0).sum(),s[m].sum(),d[m].sum(),100*(r['t20'][p]-r['t20'][q])[m].sum(),100*(r['cut'][p]-r['cut'][q])[m].sum()]
    return W
def show(t,W):
    rng=np.random.default_rng(1); B=W[rng.integers(0,len(W),(1000,len(W)))].sum(1); S=W.sum(0); print('\n'+t); print(f'{"Data Golf gap":16}{"JBB":11}{"pairs":>8}  better first two rounds     strokes a round (Data Golf said)   top 20 gap  made cut gap')
    for g,(a,b) in enumerate(G):
        for c in range(3):
            s=S[g,c]; w=100*B[:,g,c,1]/B[:,g,c,0]; print(f'{f"{a:.2f} to {b:.2f}":16}{A[c]:11}{int(s[0]):8}  {100*s[1]/s[0]:.1f}% [{np.percentile(w,5):.1f}, {np.percentile(w,95):.1f}]   {s[2]/s[0]:+.2f} ({s[3]/s[0]:+.2f})   {s[4]/s[0]:+5.1f}   {s[5]/s[0]:+5.1f}')
        q=100*(B[:,g,0,1]/B[:,g,0,0]-B[:,g,2,1]/B[:,g,2,0]); print(f'{"":16}agree minus disagree {100*(S[g,0,1]/S[g,0,0]-S[g,2,1]/S[g,2,0]):+.1f} [{np.percentile(q,5):+.1f}, {np.percentile(q,95):+.1f}]')
if __name__=='__main__':
    X=[r for r in L.run([2020,2021,2022,2023,2024]) if not r['major']]; Y=[r for r in L.run([2025,2026]) if not r['major']]
    u=[]
    for r in X+Y: n=len(r['x']); j=np.argsort(np.argsort(r['raw']))/(n-1); u.append((r['nudge'][j>=.8].mean(),r['nudge'][j<=.2].mean(),r['nudge'][(j>.4)&(j<.6)].mean()))
    print('what JBB is worth in strokes a round: top fifth %+.2f, middle %+.2f, bottom fifth %+.2f'%(np.mean(u,0)[0],np.mean(u,0)[2],np.mean(u,0)[1]))
    for t,lo,hi in (('RANKED 31 AND DOWN',31,999),('TOP 30',1,30)):
        show(t+', all seven years',table(X+Y,lo,hi)); show(t+', 2025-26 only',table(Y,lo,hi))
