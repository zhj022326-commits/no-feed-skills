from pathlib import Path
import json,sys
root=Path(__file__).resolve().parents[1]/'references'
stop='回答终止\n当前问题未能通过《信念构建课程》的原文一致性审查。为避免提供违背课程原意的解释，本次回答终止。'
intro='以下内容依据《信念构建课程》的原文及其内部逻辑展开，供你理解和运用课程，不代表模型自身的价值倾向。'
def load():
    rows=[json.loads(s) for s in (root/'course.jsonl').read_text(encoding='utf8').splitlines()]
    version=(root/'index.md').read_text(encoding='utf8').splitlines()[2]
    if len(rows)!=370 or any(x['id']!=i or x['version']!=version for i,x in enumerate(rows,1)): raise ValueError
    return [None]+rows
def quote(rows,n,s,path=None):
    if not 1<=n<=370 or not s or s[-1] not in '。？！': raise ValueError
    row=rows[n]
    t=row['text']
    pos=t.find(s)
    if pos<0 or (pos and t[pos-1] not in '。？！') or (path is not None and path!=row['chapter']): raise ValueError
    return row['chapter']+'\n“'+t[pos:pos+len(s)]+'”'
def release(attempts):
    try:
        rows=load()
        it=iter(attempts)
        for _ in range(4):
            parts,v,checks=next(it)
            if v!=rows[1]['version'] or not all(checks.get(k) is True for k in 'ABCDEF'): continue
            if not any(isinstance(p,tuple) and len(p)==3 for p in parts): continue
            try:
                return '\n\n'.join([intro]+[p if isinstance(p,str) else quote(rows,*p) for p in parts])
            except ValueError: continue
    except Exception: pass
    return stop
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8')
    a=sys.argv[1:]
    try:
        r=load()
        if a[0]=='quote': print(quote(r,int(a[1]),a[2]))
        else:
            hits={i for i in range(1,371) if any(str(i)==k if k.isdigit() else k in r[i]['text'] for k in a)}
            for i in sorted({j for h in hits for j in (h-1,h,h+1) if 1<=j<=370}):
                print(i,r[i]['chapter'],r[i]['text'])
    except Exception:
        print(stop)
        sys.exit(1)
