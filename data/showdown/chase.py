"""The chase meter: how far a source's showdown projection (or the public's ownership) moves for golfers who have beaten their number this week.
What really carries over (data/research/showdown): about 0.06 of a stroke into round 2, 0.02 to 0.03 after that. A source near that is sticking to its priors; well above it is chasing.
  from chase import meter;  meter(values, x, s, classic_salary)   one number a golfer each, same order"""
import numpy as np
TRUTH={2:.064,3:.024,4:.027}
def meter(v,x,s,B=1000,seed=0):
    """v = the source's points (or log ownership); x = pre-tournament strokes; s = strokes a round better than expected so far. Returns weight on this week per unit of weight on the pre-tournament number, with a 90% range."""
    v,x,s=(np.asarray(a,float) for a in(v,x,s)); ok=~(np.isnan(v)|np.isnan(x)|np.isnan(s)); v,x,s=v[ok],x[ok],s[ok]; n=len(v); X=np.c_[np.ones(n),x,s]; f=lambda i:(lambda b:b[2]/b[1])(np.linalg.lstsq(X[i],v[i],rcond=None)[0]); rng=np.random.default_rng(seed); b=[f(rng.integers(0,n,n)) for _ in range(B)]; return f(np.arange(n)),np.percentile(b,5),np.percentile(b,95),n
def verdict(m,k): w,lo,hi,_=m; t=TRUTH[k]; return 'chasing' if lo>t+.05 else 'too slow to react' if hi<t-.05 else 'about right' if hi-lo<.25 else 'too few golfers to say'
if __name__=='__main__':      # self test: made-up sources with a known amount of chasing
    rng=np.random.default_rng(1); x=rng.normal(0,.8,140); s=rng.normal(0,2.6,140)
    for w in (0,.06,.2,.5): m=meter(40+3.7*(x+w*s)+rng.normal(0,1.5,140),x,s); print(f'really {w:.2f} -> measured {m[0]:.2f} [{m[1]:.2f}, {m[2]:.2f}]  {verdict(m,2)}')
