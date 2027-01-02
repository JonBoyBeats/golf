"""Turn the chance of a lineup into expected copies. Fit on college, each slate left out in turn, then NBA untouched."""
import pickle,json,numpy as np
SP='/tmp/claude-0/s/081726653978/scratchpad/'; Z=pickle.load(open(SP+'copies.pkl','rb'))
def feats(z,kind): l=np.clip(np.log(z['N']-1)+z['lp'],-16,8); c=[np.ones(len(l)),l]; c+=[np.clip(l+4,0,None)] if 'bend' in kind else []; c+=[np.clip(z['proj'],-3,3)] if 'proj' in kind else []; return np.stack(c,1)
def fit(Y,kind):                                           # Poisson fit, each contest the same weight
    X=np.concatenate([feats(z,kind) for z in Y]); y=np.concatenate([np.minimum(z['others'],60) for z in Y]).astype(float); w=np.concatenate([np.full(len(z['others']),1/len(z['others'])) for z in Y]); b=np.zeros(X.shape[1]); b[0]=-1; b[1]=.4
    for _ in range(60): m=np.exp(np.clip(X@b,-20,6)); H=(X*(w*m)[:,None]).T@X+1e-8*np.eye(len(b)); st=np.linalg.solve(H,X.T@(w*(y-m))); b+=np.clip(st,-1,1); 
    return b
pred=lambda z,b,kind:np.exp(np.clip(feats(z,kind)@b,-20,6))
def table(Y,P,tag):
    p=np.concatenate(P); o=np.concatenate([z['others'] for z in Y]); q=np.quantile(p,[.2,.4,.6,.8,.95]); b=np.searchsorted(q,p); r=[(p[b==j].mean(),np.minimum(o[b==j],60).mean(),(o[b==j]>0).mean()) for j in range(6)]; print(f'{tag}\n   group      '+''.join(f'{g:>10}' for g in ('lowest 5th','2nd','3rd','4th','80-95%','top 5%'))); [print(f'   {n:11}'+''.join(f'{x[i]:10.2f}' if i<2 else f'{x[i]:10.0%}' for x in r)) for i,n in enumerate(('predicted','real','any copy'))]
    f=b>=4; l=b==0; print(f'   most-copied fifth vs least: {np.minimum(o[f],60).mean():.2f} vs {np.minimum(o[l],60).mean():.3f}')
C=[z for z in Z if z['sp']=='cbb']; A=[z for z in Z if z['sp']=='nba']; sl=sorted({z['slate'] for z in C})
if __name__=="__main__":
    for kind in ('plain','bend','proj','bend proj'):
        P=[None]*len(C)
        for s in sl:
            b=fit([z for z in C if z['slate']!=s],kind)
            for i,z in enumerate(C):
                if z['slate']==s: P[i]=pred(z,b,kind)
        o=np.concatenate([np.minimum(z['others'],60) for z in C]); p=np.concatenate(P); b=fit(C,kind); print('\n==',kind,b.round(3),'| left-out score (lower is better) %.4f'%np.mean(p-o*np.log(p))); table(C,P,'college, each slate left out'); table(A,[pred(z,b,kind) for z in A],'NBA, fit on college only')
