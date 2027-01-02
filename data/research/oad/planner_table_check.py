"""What one published PoolGenius planner table (10 golfers, 7 events, $K) says about where to use stars."""
from functools import lru_cache
ev="Masters USOpen Players Genesis API Memorial PGA".split()
T=dict(Scheffler=[1500,1250,1380,1290,1390,1430,1070],Fitzpatrick=[570,470,540,530,610,590,410],Rahm=[770,720,None,None,None,None,590],Burns=[540,480,500,520,550,610,390],Schauffele=[760,640,650,700,720,730,530],SiWoo=[430,380,420,420,490,530,310],McIlroy=[800,670,710,740,790,780,570],Young=[570,410,530,570,600,530,400],Bridgeman=[430,370,420,490,480,470,310],Aberg=[570,490,540,520,620,590,380])
n=list(T)
def best(force={},drop=()):
    @lru_cache(None)
    def f(j,used):
        if j==7: return 0,()
        o=(-10**9,())
        for i,g in enumerate(n):
            if used>>i&1 or g in drop or T[g][j] is None or (g in force and force[g]!=j): continue
            v,p=f(j+1,used|1<<i); o=max(o,(v+T[g][j],((ev[j],g),)+p))
        return o
    v,p=f(0,0)
    return (v,p) if all(g in dict((b,a) for a,b in p) for g in force) else (None,p)
if __name__=='__main__':
    b,p=best(); print('best plan',b,p)
    for g in('Scheffler','McIlroy','Rahm'): print(g,'cost by event',{e:(best({g:j})[0] or 0)-b for j,e in enumerate(ev) if T[g][j]})
    print('without Rahm',best(drop=('Rahm',))[0]-b)
    o=[g for g in n if g!='Rahm']; print('average by event, no Rahm',{e:round(sum(T[g][j] for g in o)/9) for j,e in enumerate(ev)})
