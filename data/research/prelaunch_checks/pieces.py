"""Which JBB pieces change in January and February? 2020-2024, strokes a round per step beyond Data Golf."""
import sys,numpy as np
from pathlib import Path
from datetime import date
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'round7_levels_and_events')); from common import *
m=np.array([date.fromordinal(int(e)).month for e in d['end']]); al=np.ones(n,bool)
for l,w in (('January',m==1),('February',m==2),('Jan-Feb',m<=2),('rest',m>2)):
    print(l,'golfers',int(w.sum()),' | '.join('%s %+.3f +/-%.3f'%(k,*(lambda b,s:(b,1.645*s))(*slope(y,prob[:,2],ST[k],w))) for k in ('Tee to green form','3+ rounds, last 12','Short putting','Time off (played last week)','Our score')))
