from pathlib import Path
from hashlib import sha256
from sys import argv
from docx import Document
import json
p=Path(argv[1])
a=[x.text for x in Document(p).paragraphs if x.text.strip()]
# Exclude the cover, contents and generation notice from course evidence.
assert len(a)==415 and a[19]=='原理篇 Principles' and a[-1].startswith('|（注：')
a=a[19:-1]
assert a[134]=='信念与伦理' and a[159]=='实践篇 Practice' and a[344]=='构建伦理的语法'
v='用户提供版 '+sha256(p.read_bytes()).hexdigest()
r=Path(__file__).resolve().parents[1]/'references'
idx=[p.name,v]
rows=[]
path=[]
for n,t in enumerate(a,1):
    k=0 if n in (1, 160) else 1 if n in (2, 47, 110, 135, 161, 181, 190, 200, 218, 231, 249, 276, 311, 374) else 2 if n in (8, 17, 22, 28, 51, 68, 112, 115, 120, 124, 129, 254, 260, 268, 280, 288, 297, 305, 316, 324, 335, 345, 384, 391) else 3 if n in (347, 350, 353, 356, 359, 362, 366, 370) else None
    if k is not None:
        path=path[:k]+[t]
        idx.append(f"P{n} "+' / '.join(path))
    rows.append(dict(version=v,id=n,chapter=' / '.join(path),text=t,prev=n-1 or None,next=n+1 if n<len(a) else None))
(r/'course.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows),encoding='utf8')
(r/'index.md').write_text('\n\n'.join(idx),encoding='utf8')
