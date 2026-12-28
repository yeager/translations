from pathlib import Path
from fluent.syntax import FluentParser,FluentSerializer,ast
from collections import Counter
import csv,json,subprocess,tempfile,polib,re
r=Path(__file__).resolve().parent
def entries(s):
 b=FluentParser().parse(s).body
 assert not any(isinstance(x,ast.Junk) for x in b)
 return {x.id.name:x for x in b if isinstance(x,ast.Message)}
def walk(x,typ):
 if isinstance(x,typ):yield x
 if isinstance(x,ast.BaseNode):
  for k,v in vars(x).items():
   if k not in ['span','comment']:yield from walk(v,typ)
 elif isinstance(x,list):
  for v in x:yield from walk(v,typ)
def sig(x):
 return Counter(v.id.name for v in walk(x,ast.VariableReference)),Counter((type(v.key).__name__,getattr(v.key,'name',getattr(v.key,'value',''))) for v in walk(x,ast.Variant))
ser=FluentSerializer();en={};sv={};plain=[];terms=[];new_count=0;fixed_count=0
bank=Path('/usr/share/swedish-foss-terminology/termbank-flat.csv')
with bank.open(encoding='utf-8-sig',newline='') as f:
 glossary=[row for row in csv.DictReader(f) if row.get('confidence') and float(row['confidence'])>=.9]
from collections import defaultdict
byword=defaultdict(list)
for row in glossary:
 src=row['source'].strip()
 words=re.findall(r'\w+',src.casefold())
 if len(src)>=5 and words:byword[words[0]].append(row)
for name in ['taskbar','start','shell','switchers','quick-settings','notifications','osd','sign-in','lock','session','system','guard','capture','tandem','prompt']:
 a=entries((r/f'source/en/{name}.ftl').read_text());b=entries((r/f'reviewed/sv/{name}.ftl').read_text());old=entries((r/f'source/sv/{name}.ftl').read_text())
 assert a.keys()==b.keys()
 fixes=entries((r/f'corrections/{name}.ftl').read_text()) if (r/f'corrections/{name}.ftl').exists() else {}
 for k in a:
  assert sig(a[k])==sig(b[k]),(name,k,sig(a[k]),sig(b[k]))
  if k in old and k not in fixes:continue
  if k in old:fixed_count+=1
  else:new_count+=1
  key=name+'::'+k
  def lint_text(e):
   raw=ser.serialize_entry(e)
   return re.sub(r'(?m)^\s*\.[a-zA-Z0-9-]+ = ?', '',re.sub(r'^-?[a-zA-Z0-9-]+ = ?', '',raw)).strip()
  en[key]=lint_text(a[k]);sv[key]=lint_text(b[k])
  txt=' '.join(x.value for x in walk(b[k],ast.TextElement))
  plain.append(txt)
  words=set(re.findall(r'\w+',en[key].casefold()))
  for word in sorted(words):
   for row in byword[word]:
    src=row['source'].strip()
    if re.search(r'(?<!\w)'+re.escape(src)+r'(?!\w)',en[key],re.I):
     terms.append([name,k,src,row['canonical'],'match' if row['canonical'].casefold() in txt.casefold() else 'review'])
q=r/'qa';q.mkdir(exist_ok=True)
with (q/'terminology.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['file','key','source','canonical','status']);w.writerows(terms)
with tempfile.TemporaryDirectory() as td:
 t=Path(td);(t/'en.json').write_text(json.dumps(en,ensure_ascii=False));(t/'sv.json').write_text(json.dumps(sv,ensure_ascii=False));(t/'sv.txt').write_text('\n'.join(plain)+'\n')
 po=polib.POFile();po.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
 for k in en:po.append(polib.POEntry(msgctxt=k,msgid=en[k],msgstr=sv[k]))
 po.save(str(t/'sv.po'))
 cmds={'lint':['l10n-lint',str(t/'sv.json'),'--reference',str(t/'en.json'),'--language','sv','--terminology','--glossary',str(r.parent/'terminology.tsv'),'--format','json','--output',str(t/'lint.json')], 'msgfmt':['msgfmt','--check','-o','/dev/null',str(t/'sv.po')], 'consistency':['svlang','consistency',str(t/'sv.po')], 'svlang':['svlang','check','--file',str(t/'sv.txt')], 'hunspell':['hunspell','-d','sv_SE','-l']}
 status={}
 for name,cmd in cmds.items():
  p=subprocess.run(cmd,input=(t/'sv.txt').read_bytes() if name=='hunspell' else None,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  status[name]=p.returncode
  data=(t/'lint.json').read_bytes() if name=='lint' and (t/'lint.json').exists() else p.stdout
  data=data.replace(str(t).encode(),b'<temporary>')
  data=b'\n'.join(line.rstrip() for line in data.splitlines())+b'\n'
  (q/(name+'.txt')).write_bytes(data)
 (q/'summary.json').write_text(json.dumps({'new_entries':new_count,'corrected_entries':fixed_count,'format_errors':0,'exit_codes':status,'terminology_candidates':len(terms),'note':'Terminology matches, spelling and style findings require contextual review.'},indent=2)+'\n')
 print(len(en),status)
