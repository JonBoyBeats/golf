"""Jon's use: inside a peer group of similar golfers, are our top two better than our bottom two? Locked version 1, nothing tuned.
Peers = neighbours in Data Golf's rank (stand-in for salary or ADP). Majors left out. 2025-26 was already opened for the one-time check, so this is description, not a new test."""
import numpy as np, locked as L
def rows(O,size,lo,hi):
    W=[]
    for r in O:
        if r['major']: continue
        o=np.argsort(r['rank']); o=o[(r['rank'][o]>=lo)&(r['rank'][o]<=hi)]; t=np.zeros(19)
        for g in range(0,len(o)-size+1,size):
            k=o[g:g+size]; k=k[~np.isnan(r['sg'][k])]
            if len(k)<size-1: continue
            s=k[np.argsort(-r['raw'][k],kind='stable')]; T,B=s[:2],s[-2:]; best=k[np.argmax(r['sg'][k]+1e-9*r['x'][k])]; worst=k[np.argmin(r['sg'][k])]; dg=k[np.argsort(r['rank'][k])][:2]
            f=lambda a,i:(r[a]-0)[i].sum()
            t+=[1,f('sg',T)-f('x',T),f('sg',B)-f('x',B),f('t20',T),f('p20',T),f('t20',B),f('p20',B),f('t10',T),f('p10',T),f('t10',B),f('p10',B),best in T,best in B,best in dg,worst in B,2/len(k)]+([f('cut',T),f('cut',B),1] if r['hascut'] else [0,0,0])
        if t[0]: W.append(t)
    return np.array(W)
def show(l,W):
    f=dict(strokes=lambda T:(T[1]-T[2])/(2*T[0]),t20=lambda T:100*((T[3]-T[4])-(T[5]-T[6]))/(2*T[0]),t10=lambda T:100*((T[7]-T[8])-(T[9]-T[10]))/(2*T[0]),cut=lambda T:100*(T[16]-T[17])/(2*T[18]),best=lambda T:100*T[11]/T[0],bestB=lambda T:100*T[12]/T[0])
    rng=np.random.default_rng(3); b=W[rng.integers(0,len(W),(2000,len(W)))].sum(1); S=W.sum(0); c=lambda k,d:'%+.*f [%+.*f, %+.*f]'%(d,f[k](S),d,np.percentile([f[k](q) for q in b],5),d,np.percentile([f[k](q) for q in b],95))
    print(f'{l:26} groups {int(S[0]):5} | top two minus bottom two: strokes {c("strokes",2)}  made cut {c("cut",1)}  top 20 {c("t20",1)}  top 10 {c("t10",1)} | best of group was in our top two {100*S[11]/S[0]:.0f}%, bottom two {100*S[12]/S[0]:.0f}%, luck {100*S[15]/S[0]:.0f}%, Data Golf first two {100*S[13]/S[0]:.0f}% | raw top 20: {100*S[3]/(2*S[0]):.1f}% vs {100*S[5]/(2*S[0]):.1f}%, cut {100*S[16]/(2*S[18]):.1f}% vs {100*S[17]/(2*S[18]):.1f}%')
if __name__=='__main__':
    A=L.run([2020,2021,2022,2023,2024]); B=L.run([2025,2026])
    for yr,O in (('2020-24 (built on)',A),('2025-26 (new)',B),('all seven years',A+B)):
        print('\n'+yr)
        for l,s,lo,hi in (('groups of 6, ranked 31+',6,31,999),('groups of 6, top 30',6,1,30),('groups of 6, 31-60',6,31,60),('groups of 6, 61-100',6,61,100),('groups of 4, ranked 31+',4,31,999),('groups of 8, ranked 31+',8,31,999)): show(l,rows(O,s,lo,hi))
