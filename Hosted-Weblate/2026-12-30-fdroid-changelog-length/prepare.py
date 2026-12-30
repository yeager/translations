from pathlib import Path
import json,runpy,polib
p=Path(__file__).resolve().parent
base=json.loads((p.parent/'fdroid-checks-sv-20261230/baseline.json').read_text())['client-changelog']
texts=runpy.run_path(str(p/'compact.py'))['TEXT']
q=polib.POFile()
q.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Project-Id-Version':'F-Droid','MIME-Version':'1.0','Content-Transfer-Encoding':'8bit'}
out={}
for u in base:
 i=u['id'];src=u['source'][0];s=texts[i]
 if i==138180344:s=s.replace('F-Droid 1.0!','F-Droid 1.0!\n\nStora nyheter i denna utgåva:')
 if i==138180364:s=s.replace('och bilder','och bilder').replace('bilder och\n  annan','bilder och annan')
 extra=src.count('\n')-s.count('\n')
 while extra>0 and '\n* ' in s and len(s)<500:
  s=s.replace('\n* ','\n\n* ',1);extra-=1
 assert len(s)<=500,(i,len(s))
 out[str(i)]=s
 q.append(polib.POEntry(msgctxt=str(i),msgid=src,msgstr=s))
 print(i,len(s),'newlines',src.count('\n'),s.count('\n'))
q.save(str(p/'compact.po'))
(p/'proposed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
