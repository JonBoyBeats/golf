"""What it took to win a segment in 2026 RickRunGood (top 16 paid then, top 25 in 2027)."""
from claims import *
C=np.cumsum([0,9,4,4,5,4,5]); tot=np.zeros(n,int); bigt=[]
for s in range(6):
    k=list(range(C[s],C[s+1])); v=S[:,k].sum(1); o=np.argsort(-v,kind='stable'); b=[j for j in k if j in BIG]; t=o[:25]; tot[t]+=1; w=win[t][:,k].sum(1)
    be=P and max(k,key=lambda j:S[t,j].mean()); share=S[t][:,be].sum()/v[t].sum()
    cs=S[:,:C[s]].sum(1) if s else None; before=(lambda r:int(np.median(r[t])))(np.argsort(np.argsort(-cs,kind='stable'))+1) if s else '-'
    print(f'segment {s+1}: {len(k)} events, {len(b)} big | 1st {v[o[0]]/1e6:.1f}M, 10th {v[o[9]]/1e6:.1f}M, 25th {v[o[24]]/1e6:.1f}M, middle {np.median(v)/1e6:.1f}M | top 25 had {w.mean():.1f} winners, {(win[t][:,b].sum(1)>0).mean():.0%} with a big one | {share:.0%} of their money from {EV[be][1][:22]} (average popularity of picks there {np.nanmean(pop[t,be]):.1%}) | median season place before it {before} | cashed the season {cash[t].mean():.0%} | popularity of all picks {np.nanmean(pop[t][:,k]):.1%} against {np.nanmean(pop[:,k]):.1%}')
print('entries placing in a segment top 25:',(tot>0).sum(),'| twice or more',(tot>1).sum())
