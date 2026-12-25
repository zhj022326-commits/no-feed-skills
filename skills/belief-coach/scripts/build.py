from pathlib import Path
from hashlib import sha256
from sys import argv
from docx import Document
import json
p=Path(argv[1])
a=[x.text for x in Document(p).paragraphs if x.text.strip()]
assert len(a)==370 and a[319]=='构建伦理的语法'
v='用户提供版 '+sha256(p.read_bytes()).hexdigest()
r=Path(__file__).resolve().parents[1]/'references'
idx=[p.name,v]
rows=[]
path=[]
for n,t in enumerate(a,1):
    k=0 if n in (1,135) else 1 if n in (2,47,110,136,156,165,175,193,206,224,251,286,349) else 2 if n in (8,17,22,28,51,68,112,115,120,124,129,229,235,243,255,263,272,280,291,299,310,320,359,366) else 3 if n in (322,325,328,331,334,337,341,345) else None
    if k is not None:
        path=path[:k]+[t]
        idx.append(f"P{n} "+' / '.join(path))
    rows.append(dict(version=v,id=n,chapter=' / '.join(path),text=t,prev=n-1 or None,next=n+1 if n<len(a) else None))
(r/'course.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows),encoding='utf8')
(r/'index.md').write_text('\n\n'.join(idx),encoding='utf8')
