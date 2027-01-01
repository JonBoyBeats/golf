"""Weekly golf sheet: Data Golf, JBB Score, Floor, Ceiling, Tags. Uses the locked version 1 recipe; nothing is tuned here.
  python3 board/build_sheet.py --past 2026_493     a past event, as it would have looked beforehand
  python3 board/build_sheet.py --live              this week's PGA Tour event (needs DATAGOLF_API_KEY and last year's Betsperts Off the Tee and Putting Ranges)"""
import sys,re,numpy as np
from pathlib import Path
from datetime import date,timedelta
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.formatting.rule import ColorScaleRule
R=Path(__file__).resolve().parents[1]; sys.path[:0]=[str(R/'data/research/score_v1'),str(R/'data/datagolf')]; import locked as L
pct=lambda v:np.round(100*np.argsort(np.argsort(v,kind='stable'),kind='stable')/(len(v)-1))
def past(key):
    y,eid=key.split('_'); p=L.rd(L.H/f'predictions/{key}.json.gz'); ev,G,LAST=L.load(int(y)); e=ev[int(y),eid]; q=[g for g in p['baseline_history_fit'] if g.get('top_20') is not None]
    cn=[s[r]['course_num'] for s in e['scores'] for r in ('round_1','round_2') if s.get(r)]; end=L.D(e['event_completed'])
    return q,p['event_name'],end,[c for c in set(cn) if cn.count(c)>=.1*len(cn)],G,LAST,int(y)
def live(refresh=True):
    import pull_history as H
    S=H.get('get-schedule',tour='pga',upcoming_only='yes')['schedule']; today=date.today().isoformat(); nxt=min((s for s in S if s['start_date']>=today),key=lambda s:s['start_date'])
    p=H.get('preds/pre-tournament',tour='pga',dead_heat='yes',odds_format='percent',add_position='10,20')
    if L.nm(p['event_name'])!=L.nm(nxt['event_name']): sys.exit(f"Data Golf's predictions are still for {p['event_name']}; {nxt['event_name']} is not up yet.")
    if refresh:
        for y in {date.today().year,date.today().year-1}:
            for t in ('pga','kft','euro','liv'):
                d=H.get('historical-raw-data/rounds',tour=t,event_id='all',year=y)
                if d and '_err' not in d: H.save(f'rounds/{t}_{y}.json.gz',d)
    return assemble(p,nxt)
def assemble(p,s):
    st=date.fromisoformat(s['start_date']); ev,G,LAST=L.load(st.year); return [g for g in p['baseline_history_fit'] if g.get('top_20') is not None],p['event_name'],(st+timedelta(days=3)).toordinal(),[int(c) for c in str(s['course_key']).split(';')],G,LAST,st.year
def table(q,name,end,courses,G,LAST,y,bets=None):
    g=lambda k:np.array([a[k] for a in q],float); ids=[a['dg_id'] for a in q]; r=L.recipe(ids,[a['player_name'] for a in q],g('make_cut'),g('top_20'),name,end,courses,G,LAST,bets if bets is not None else L.betsperts(y-1))
    jbb,fl,ce=pct(r['raw']),pct(r['floorv']),pct(r['ceilv']); fade=(r['rest']==-1)&(jbb<=20); show=r['live']&(r['form']|fade); out=[]
    for j,a in enumerate(q):
        l=[d for d in LAST.get(ids[j],[]) if d<end-3]; h=G.get(ids[j]); tr=0 if h is None else int(((h[:,0]<end-3)&~np.isnan(h[:,2])).sum())
        why='' if show[j] else 'Major' if r['major'] else 'Top 30: use Data Golf' if r['rank'][j]<=L.QUIET_RANK else 'No form read'
        f,l2=a['player_name'].split(',',1) if ',' in a['player_name'] else (a['player_name'],''); z=lambda v:None if np.isnan(v) else int(round(100*L.ND.cdf(v)))
        out.append(dict(n=f'{l2.strip()} {f.strip()}'.strip(),x=round(float(r['x'][j]),2),jbb=int(jbb[j]) if show[j] else None,floor=int(fl[j]) if r['form'][j] else None,ceil=int(ce[j]) if r['form'][j] else None,tags=', '.join(t for t,m in r['tags'].items() if m[j]) if show[j] and r['form'][j] and r['like'][j] else '',
            rank=int(r['rank'][j]),cut=a['make_cut'],t20=a['top_20'],t10=a['top_10'],win=a['win'],t2g=z(r['Z'][j,0]),big=z(r['Z'][j,1]),putt=z(r['short'][j]),dist=z(r['Z'][j,4]),dbl=z(r['Z'][j,5]),hist=z(r['Z'][j,6]),off=max(0,int(round((end-3-l[-1])/7))-1) if l else None,tr=tr,why=why))
    return sorted(out,key=lambda o:-o['x']),r
def write(rows,title,sub,path,major=False,jan=False):
    F='Arial'; W=Workbook(); w=W.active; w.title='Board'; head=Font(name=F,bold=True,color='FFFFFF',size=11); dark=PatternFill('solid',fgColor='1F2937'); mid=Alignment(horizontal='center',vertical='center'); thin=Border(bottom=Side(style='thin',color='E5E7EB'))
    def top(s,t,u,n):
        s['A1']=t; s['A1'].font=Font(name=F,bold=True,size=14); s['A2']=u; s['A2'].font=Font(name=F,size=10,color='6B7280'); s.sheet_view.showGridLines=False; s.freeze_panes='B4'
    def grid(s,cols,key):
        for c,(h,k,wd,fmt) in enumerate(cols,1):
            t=s.cell(3,c,h); t.font=head; t.fill=dark; t.alignment=Alignment(horizontal='left' if c==1 or k=='tags' or k=='why' else 'center',vertical='center',wrap_text=True); s.column_dimensions[t.column_letter].width=wd
            for i,o in enumerate(rows,4):
                v=o[k]; d=s.cell(i,c,v if v!='' else None); d.font=Font(name=F,size=11,bold=c==1); d.border=thin; d.alignment=Alignment(horizontal='left',vertical='center') if c==1 or k in('tags','why') else mid
                if fmt: d.number_format=fmt
        s.row_dimensions[3].height=32 if key else 24
    lo,wh,gr='F4B6B6','FFFFFF','57BB8A'; n=len(rows)+3; scale=lambda s,col,a,b,c,ty='num': s.conditional_formatting.add(f'{col}4:{col}{n}',ColorScaleRule(start_type=ty,start_value=a,start_color=lo,mid_type=ty,mid_value=b,mid_color=wh,end_type=ty,end_value=c,end_color=gr))
    note='Major this week: no JBB, lean on Data Golf.' if major else 'January: use JBB to cross golfers off, not to pick them.' if jan else 'Blank JBB = no opinion, go with Data Golf.'
    top(w,title,f'{sub}  |  {note}',5); grid(w,[('Golfer','n',30,None),('Data Golf','x',12,'+0.00;-0.00;0.00'),('JBB Score','jbb',12,'0'),('Floor','floor',12,'0'),('Ceiling','ceil',12,'0'),('Tags','tags',28,None)],False)
    x=[o['x'] for o in rows]; scale(w,'B',float(np.quantile(x,.05)),0,float(np.quantile(x,.97)))
    for c in 'CDE': scale(w,c,0,50,100)
    w.auto_filter.ref=f'A3:F{n}'
    d=W.create_sheet('Details'); top(d,'Details behind the Board','0 to 100, 50 = average for this field. Blank = not enough data.',0)
    grid(d,[('Golfer','n',30,None),('Data Golf rank','rank',10,'0'),('Made cut','cut',10,'0%'),('Top 20','t20',10,'0%'),('Top 10','t10',10,'0%'),('Win','win',10,'0.0%'),('Tee to green form','t2g',11,'0'),('Recent 3+ rounds','big',11,'0'),('Short putting','putt',11,'0'),('Weeks off','off',10,'0'),('Distance','dist',10,'0'),('Double bogeys (high = more)','dbl',14,'0'),('Course history','hist',10,'0'),('Tracked rounds','tr',10,'0'),('Why JBB is blank','why',24,None)],True); d.auto_filter.ref=f'A3:O{n}'
    for c in 'GHI': scale(d,c,0,50,100)
    g=W.create_sheet('How to read'); g.sheet_view.showGridLines=False; g.column_dimensions['A'].width=24; g.column_dimensions['B'].width=92
    T=[('How to read it',''),('Data Golf','Strokes a round better (+) or worse (-) than this week\'s field, worked out from Data Golf\'s odds. Look here first.'),('JBB Score','What we see beyond Data Golf, 0 to 100. 80+ is a like, 20 or less is a fade. 95 is not better than 85.'),('Floor','Signs he makes the cut more often than Data Golf says.'),('Ceiling','Signs he finishes top 10 more often than Data Golf says.'),('Tags','Shown only when JBB is 80 or more. Bomber is on probation.'),('',''),('Gap between two golfers','How to use JBB, ranked 31 and down'),('Under 0.10','No real gap. Let JBB decide.'),('0.10 to 0.25','Soft gap. Trust it if JBB agrees; call them even if it does not.'),('0.25 to 0.50','Real gap. JBB can shrink it, not flip it.'),('Over 0.50','Go with Data Golf.'),('',''),('DraftKings','JBB and Ceiling of 20 or less are reasons to cross a golfer off. A high JBB on its own has not earned extra points.'),('Blank JBB','Data Golf\'s top 30, majors, or not enough tracked rounds to read his form. The Details tab says which.')]
    for i,(a,b) in enumerate(T,1):
        for c,v in ((1,a),(2,b)): t=g.cell(i,c,v or None); t.font=Font(name=F,size=14 if i==1 else 11,bold=c==1 or i==8); t.alignment=Alignment(wrap_text=True,vertical='top')
    path.parent.mkdir(parents=True,exist_ok=True); W.save(path)
if __name__=='__main__':
    if '--live' in sys.argv: a=live()
    elif '--past' in sys.argv: a=past(sys.argv[sys.argv.index('--past')+1])
    else: sys.exit(__doc__)
    rows,r=table(*a); end=date.fromordinal(a[2]); name=re.sub(r'[^A-Za-z0-9]+','_',a[1]).strip('_'); f=R/f'board/sheets/{end.isoformat()}_{name}.xlsx'
    write(rows,a[1],f"{len(rows)} golfers  |  ends {end:%b} {end.day}, {end.year}",f,r['major'],end.month==1); print(f,len(rows),'golfers; JBB shown',sum(o['jbb'] is not None for o in rows),'tags',sum(bool(o['tags']) for o in rows))
