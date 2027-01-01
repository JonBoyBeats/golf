"""Build each slate's 30,000-lineup layered bank once, with what we know before lock and the real finish."""
import sys,pickle; sys.path.insert(0,'/home/user/golf/data/research/dk_cut')
import cut as C,numpy as np
from multiprocessing import Pool
OUT='/tmp/claude-0/s/081726653978/scratchpad/banks.pkl'
def one(a):
    i,o=a; g,L,t,F,fin=C.setup(i,o,30000); miss=(~o['cut'][np.argsort(-o['own'])[:5]]).sum(); return dict(i=i,year=o['year'],L=L.astype(np.int16),t=t,fin=fin,proj=o['proj'][L].sum(1),c6=np.log(np.clip(o['pc'],.02,1))[L].sum(1),own=g[L].sum(1)*100,sal=o['sal'][L].sum(1),n=len(o['sal']),miss=miss,six=o['cut'][L].sum(1)==6)
if __name__=='__main__':
    with Pool(4) as q: X=q.map(one,list(enumerate(C.B.slates())),chunksize=2)
    pickle.dump(X,open(OUT,'wb')); print(len(X))
