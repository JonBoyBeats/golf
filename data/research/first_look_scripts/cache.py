import openpyxl,pickle
from concurrent.futures import ProcessPoolExecutor
def load(d):
    b=openpyxl.load_workbook('x/s.xlsx',data_only=d,read_only=True)
    return {s.title:[[ (c if isinstance(c,(int,float)) else (None if c is None else str(c))) for c in r] for r in s.iter_rows(values_only=True)] for s in b}
if __name__=='__main__':
    with ProcessPoolExecutor(2) as p: pickle.dump(tuple(p.map(load,[False,True])),open('c.pkl','wb'))
