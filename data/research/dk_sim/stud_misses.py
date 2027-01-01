"""When the favorites miss the cut, who gains? Simulated (1,500 tournaments a slate) and real (204 slates). Groups by Data Golf rank in the field. Gains are against each golfer's own average."""
import sim as S,numpy as np
from multiprocessing import Pool
G=[(2,5),(6,10),(11,20),(21,50),(51,200)]; C=['best misses','2+ of top five miss','3+ of top five miss']
def one(a):
    o,s=a; P,mk,rk=S.points(o,1500,np.random.default_rng(s)); od=np.argsort(-o['x']); P,mk,rk=P[:,od],mk[:,od],rk[:,od]; m=(~mk[:,:5]).sum(1); w=rk==1; out=[]; c=o['cut'][od]; rm=(~c[:5]).sum(); res=(o['pts']-o['proj'])[od]
    for g in (~mk[:,0],m>=2,m>=3):
        row=[]
        for l,h in G:
            J=np.arange(l-1,min(h,len(od)))
            if g.sum()<20: row.append([np.nan]*7); continue
            gone=~mk[g][:,J]; A=P[g][:,J]; made=mk[:,J]
            # survivors only: same golfers, made the cut, this scenario vs all tournaments
            num=np.where(~gone,A,np.nan); base=np.where(made,P[:,J],np.nan); b=np.nanmean(base,0); wb=np.array([w[:,j][mk[:,j]].mean() if mk[:,j].any() else np.nan for j in J]); ws=np.array([w[g][:,j][mk[g][:,j]].mean() if mk[g][:,j].any() else np.nan for j in J]); ps=np.nanmean(num,0); t9=lambda M,K:np.array([(M[:,i][K[:,i]]>=100).mean() if K[:,i].any() else np.nan for i in range(len(J))])
            row.append([np.nanmean(ps-b),np.nanmean(wb),np.nanmean(ws),np.nanmean(t9(P[:,J],made)),np.nanmean(t9(A,~gone)),0,0])
        out.append(row)
    R=[[res[l-1:h][c[l-1:h]].mean() if c[l-1:h].any() else np.nan for l,h in G],[res[l-1:h].mean() for l,h in G]]
    return out,R,(not c[0]),rm
if __name__=='__main__':
    O=S.load(); S.proj(O)
    with Pool(4) as q: X=q.map(one,[(o,i) for i,o in enumerate(O)],chunksize=4)
    A=np.nanmean([x[0] for x in X],0)
    print('SIM: golfers who made the cut. points gained vs their usual made-cut week | chance to win, usual -> scenario | 100+ points, usual -> scenario')
    for i,c in enumerate(C):
        print(c)
        for j,(l,h) in enumerate(G): a=A[i,j]; print(f'  rank {l:2}-{h:3}: {a[0]:+.2f} pts | {a[1]:.1%} -> {a[2]:.1%} (x{a[2]/a[1]:.2f}) | {a[3]:.1%} -> {a[4]:.1%}')
    R=np.array([x[1] for x in X],float); b=np.array([x[2] for x in X]); m=np.array([x[3] for x in X]); rng=np.random.default_rng(0)
    print('\nREAL: average points vs projection, golfers who made the cut: scenario weeks minus other weeks [90% range]')
    for n,g in ((C[0],b),(C[1],m>=2),(C[2],m>=3)):
        print(f'{n} ({g.sum()} weeks)')
        for j,(l,h) in enumerate(G):
            u,v=R[g,0,j],R[~g,0,j]; d=[np.nanmean(rng.choice(u,len(u)))-np.nanmean(rng.choice(v,len(v))) for _ in range(2000)]; print(f'  rank {l:2}-{h:3}: {np.nanmean(u)-np.nanmean(v):+.1f} [{np.percentile(d,5):+.1f}, {np.percentile(d,95):+.1f}]')
