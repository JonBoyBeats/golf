"""Find and save past DraftKings golf showdown salaries (one contest type per round: 84, 85, 86, 87). Slow on purpose; picks up where it stopped.  scan.py FIRST LAST [working file]"""
import sys,json; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor; import dkget as K
OUT=Path(__file__).resolve().parents[2]/'showdown/history'; OUT.mkdir(parents=True,exist_ok=True); F=Path(sys.argv[3]) if len(sys.argv)>3 else OUT/'salaries.jsonl'; S=Path('/tmp/claude-0/s/081726653978/scratchpad/scan_state.json'); STEP=8; a,b=int(sys.argv[1]),int(sys.argv[2])
done=set(json.loads(S.read_text())) if S.exists() else set(); have={json.loads(l)['id'] for l in F.open()} if F.exists() else set(); seen={}
def look(i):
    if i not in seen: seen[i]=K.meta(i)
    return seen[i]
def block(i):                                              # a golf slate was hit: walk out to both ends of its block and keep the four rounds
    ids=[i]
    for d in (-1,1):
        j=i+d; miss=0
        while miss<3: m=look(j); ok=bool(m) and m['sport']=='GOLF'; miss=0 if ok else miss+1; ids+=[j] if ok else []; j+=d
    for j in sorted(set(ids)):
        m=seen[j]
        if m and m['type'] in(84,85,86,87) and 'Late' not in m['suffix'] and j not in have: p=K.players(j); have.add(j); F.open('a').write(json.dumps(dict(id=j,round=m['type']-83,start=m['start'],suffix=m['suffix'].strip(),players=[(n,s) for n,_,s in p]),separators=(',',':'),ensure_ascii=False)+'\n')
G=[i for i in range(a,b,STEP) if i not in done]
with ThreadPoolExecutor(5) as P:
    for c in range(0,len(G),40):
        part=G[c:c+40]; M=list(P.map(look,part))
        for i,m in zip(part,M):
            if m and m['sport']=='GOLF' and i not in have: block(i)
        done|=set(part); S.write_text(json.dumps(sorted(done))); 
        if c%800==0: print(part[-1],M[-1] and M[-1]['start'],len(have),'slates',flush=True); seen.clear()
print('finished',len(have),flush=True)
