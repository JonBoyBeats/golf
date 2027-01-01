"""Why is the sim too sure? When Data Golf and the public disagree, who is right? 2020 to 2024, golfers priced in a real field."""
import golf_field as G,numpy as np
S=G.S; O=S.load(); S.proj(O); O=[o for o in O if o['year']<2025]; rng=np.random.default_rng(0); R=[]
for i,o in enumerate(O):
    m=S.points(o,1500,np.random.default_rng(i))[0].mean(0); own=o['own']; k=own>.005; w=np.sqrt(own[k]); w/=w.sum(); lo=np.log(own[k]*np.exp(rng.normal(0,.3,k.sum()))); c=lambda v:v-(v*w).sum()
    R.append((w*100,np.c_[c(m[k]),c(o['sal'][k]/1000),c(lo)],c(o['pts'][k]),c(o['cut'][k].astype(float)),c(o['x'][k])))
def fit(cols,ix,y=2):
    X=np.concatenate([R[i][1][:,cols] for i in ix]); Y=np.concatenate([R[i][y] for i in ix]); w=np.concatenate([R[i][0] for i in ix]); return np.linalg.solve((X*w[:,None]).T@X,(X*w[:,None]).T@Y)
ix=np.arange(len(R))
for cols,n in (([0],'sim points alone'),([0,1],'+ salary ($1,000s)'),([0,2],'+ ownership (with 30% error)'),([0,1,2],'+ both')):
    b=fit(cols,ix); B=np.array([fit(cols,rng.integers(0,len(R),len(R))) for _ in range(400)]); print(f'{n:32}',' | '.join(f'{v:+.2f} [{np.percentile(B[:,j],5):+.2f}, {np.percentile(B[:,j],95):+.2f}]' for j,v in enumerate(b)))
