from pathlib import Path
from fluent.syntax import FluentParser,FluentSerializer,ast
import json,collections,gzip,subprocess,tempfile,polib,shutil
root=Path(__file__).resolve().parent
parser=FluentParser()
serializer=FluentSerializer()
manifest=json.loads((root/'supplements/manifest.json').read_text())
done=set(manifest.values())
for f in (root/'original').rglob('*.ftl'):
 rel=str(f.relative_to(root/'original'))
 if not rel.startswith('supplements/'):done.add(rel)
def pattern(shape):
 value,attrs=shape
 return ast.from_json(value) if value else None,[ast.Attribute(ast.Identifier(k),ast.from_json(v)) for k,v in attrs]
groups=collections.defaultdict(list)
for line in (root/'reuse-candidates.jsonl').read_text().splitlines():
 r=json.loads(line)
 if r['file'] in done:continue
 key=r['id'];value,attrs=pattern(r['candidate'])
 cls=ast.Term if key.startswith('-') else ast.Message
 msg=cls(ast.Identifier(key.lstrip('-')),value,attrs)
 source_value,source_attrs=pattern(r['source'])
 source_msg=cls(ast.Identifier(key.lstrip('-')),source_value,source_attrs)
 text=serializer.serialize_entry(msg)
 assert not any(isinstance(x,ast.Junk) for x in parser.parse(text).body),key
 groups[r['file']].append((r,msg,text))
if not groups:
 qa=root/'qa/reuse-draft';qa.mkdir(parents=True,exist_ok=True)
 for f in qa.glob('*.gz'):f.unlink()
 (qa/'summary.json').write_text(json.dumps({'files':0,'draft_entries':0,'status':'superseded','note':'All candidate files are covered by supplements/manifest.json. Review the complete catalogs in reviewed/.'},indent=2)+'\n')
 print('All reuse candidates superseded by full catalogs')
 raise SystemExit(0)
out=root/'drafts/reuse'
if out.exists():shutil.rmtree(out)
out.mkdir(parents=True,exist_ok=True)
en={};sv={};plain=[]
for path,rows in sorted(groups.items()):
 f=out/path.replace('/locales/en/','/locales/sv/')
 f.parent.mkdir(parents=True,exist_ok=True)
 f.write_text('\n'.join(text for _,_,text in rows))
 for r,msg,text in rows:
  k=path+'::'+r['id'];source_value,source_attrs=pattern(r['source'])
  cls=ast.Term if r['id'].startswith('-') else ast.Message
  en[k]=serializer.serialize_entry(cls(ast.Identifier(r['id'].lstrip('-')),source_value,source_attrs));sv[k]=text
  def textparts(x):
   if isinstance(x,ast.TextElement):return [x.value]
   if isinstance(x,ast.BaseNode):return [y for k,v in vars(x).items() if k!='span' for y in textparts(v)]
   if isinstance(x,list):return [y for v in x for y in textparts(v)]
   return []
  plain.extend(textparts(msg.value))
  for attr in msg.attributes:plain.extend(textparts(attr.value))
qa=root/'qa/reuse-draft';qa.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory() as td:
 t=Path(td)
 (t/'en.json').write_text(json.dumps(en,ensure_ascii=False))
 (t/'sv.json').write_text(json.dumps(sv,ensure_ascii=False))
 (t/'sv.txt').write_text('\n'.join(plain))
 po=polib.POFile();po.metadata={'Project-Id-Version':'Luft Swedish reuse draft','PO-Revision-Date':'2026-12-28 00:00+0000','Last-Translator':'Localization review','Language-Team':'Swedish','MIME-Version':'1.0','Content-Transfer-Encoding':'8bit','Content-Type':'text/plain; charset=UTF-8','Language':'sv','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for k in en:po.append(polib.POEntry(msgctxt=k,msgid=en[k],msgstr=sv[k]))
 po.save(str(t/'sv.po'))
 cmds={'lint':['l10n-lint',str(t/'sv.json'),'--reference',str(t/'en.json'),'--language','sv','--terminology','--glossary',str(root/'terminology.tsv'),'--format','json','--output',str(t/'lint.json')], 'msgfmt':['msgfmt','--check','-o','/dev/null',str(t/'sv.po')], 'consistency':['svlang','consistency',str(t/'sv.po')], 'svlang':['svlang','check','--file',str(t/'sv.txt')], 'hunspell':['hunspell','-d','sv_SE','-l']}
 status={}
 for name,cmd in cmds.items():
  p=subprocess.run(cmd,input=(t/'sv.txt').read_bytes() if name=='hunspell' else None,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  status[name]=p.returncode
  data=(t/'lint.json').read_bytes() if name=='lint' and (t/'lint.json').exists() else p.stdout
  (qa/(name+'.gz')).write_bytes(gzip.compress(data.replace(str(t).encode(),b'<temporary>'),mtime=0))
 (qa/'summary.json').write_text(json.dumps({'files':len(groups),'draft_entries':len(en),'exit_codes':status,'note':'Exact source matches from existing Swedish files. Drafts are partial and have not received contextual review. Do not publish without review.'},indent=2)+'\n')
 print(len(groups),len(en),status)
