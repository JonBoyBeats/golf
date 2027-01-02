import json,sys,numpy as np
A=sum([json.load(open(sys.argv[1]+f'.{p}')) for p in range(4)],[]); rng=np.random.default_rng(0); print(len(A),'slates')
ci=lambda v:(lambda b:f'{100*v.mean():5.1f}% [{100*np.percentile(b,5):.1f}, {100*np.percentile(b,95):.1f}]')(v[rng.integers(0,len(v),(3000,len(v)))].mean(1))
for k in (2,3,4):
    Q=[a for a in A if a['r']==k]; print(f'\nROUND {k}, {len(Q)} slates. Our money finishing top 10% (10% = average) | top 1%')
    for j,n in ((0,'public sticks to priors, so do we'),(2,'public chases a little (0.10), we do not'),(4,'public chases (0.20), we do not'),(5,'public chases (0.20), and so do we'),(6,'public chases hard (0.35), we do not')): v=np.array([q['res'][j] for q in Q]); print(f'  {n:42}{ci(v[:,0])} | {100*v[:,1].mean():.2f}%   most popular golfer {100*v[:,2].mean():.0f}%')
