"""How likely is one exact lineup? The simplest public that matches every player's ownership and how much salary people spend, worked out exactly (no random draws)."""
import numpy as np
S=501
def fit(own,sal,k,band,share,cls=None,lim=5,it=45):
    """own sums to k. band(s in $100s)->group, share = how often entries land in each. cls: 0 guard only, 1 forward only, 2 both (college); lim = most of a one-position type. Returns g (per player), u (per salary in $100s), log Z."""
    n=len(own); s=(sal/100).round().astype(int); b=band(np.arange(S)*100.); own=np.clip(own,1e-5,.995); g=np.log(own/(1-own))-1.1*(s-s.mean())/10*0; u=np.zeros(len(share)); two=cls is not None; sh=(k+1,lim+1,lim+1,S) if two else (k+1,S); lo=-6.;hi=6.
    def moves(i):                                          # where adding player i takes you
        a=[slice(None)]*len(sh); z=[slice(None)]*len(sh); a[0]=slice(0,k); z[0]=slice(1,k+1)
        if two and cls[i]<2: c=1+cls[i]; a[c]=slice(0,lim); z[c]=slice(1,lim+1)
        a[-1]=slice(0,S-s[i]); z[-1]=slice(s[i],S); return tuple(a),tuple(z)
    mv=[moves(i) for i in range(n)]; best=(9,None)
    for r in range(it):
        w=np.exp(g); F=np.zeros((n+1,)+sh); F[(0,)+(0,)*len(sh)]=1
        for i,(a,z) in enumerate(mv): F[i+1]=F[i]; F[i+1][z]+=w[i]*F[i][a]
        V=np.zeros(sh); V[k]=np.exp(u[b])*(b>=0); tot=(F[n]*V).sum(); m=np.empty(n); sp=np.bincount(np.clip(b,0,None),(F[n][k].reshape(-1,S).sum(0)*np.exp(u[b])*(b>=0)),len(share))/tot
        for i in range(n-1,-1,-1): a,z=mv[i]; m[i]=w[i]*(F[i][a]*V[z]).sum()/tot; V2=V.copy(); V2[a]+=w[i]*V[z]; V=V2
        miss=np.abs(m-own).max(); 
        if miss<best[0]: best=(miss,(g.copy(),u.copy(),np.log(tot)))
        if miss<.002 and np.abs(sp-share).max()<.003: break
        st=.75 if r<25 else .4; g+=st*(np.log(own/(1-own))-np.log(np.clip(m,1e-9,1-1e-9)/(1-np.clip(m,1e-9,1-1e-9)))); u+=st*np.log((share+1e-4)/(sp+1e-4)); g-=0
    return *best[1],best[0]
