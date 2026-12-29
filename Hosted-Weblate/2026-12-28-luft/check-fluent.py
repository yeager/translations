import collections,copy,gzip,json,pathlib,re,subprocess,tempfile,sys
from fluent.syntax import FluentParser,ast,FluentSerializer
root=pathlib.Path(__file__).resolve().parent
parser=FluentParser()
def entries(path):
 body=parser.parse(path.read_text()).body
 assert not any(isinstance(x,ast.Junk) for x in body),path
 return {('-' if isinstance(x,ast.Term) else '')+x.id.name:x for x in body if isinstance(x,(ast.Message,ast.Term))}
def signature(node):
 found=collections.Counter()
 def walk(x):
  if isinstance(x,ast.VariableReference):found['variable:'+x.id.name]+=1
  if isinstance(x,ast.TermReference):found['term:'+x.id.name]+=1
  if isinstance(x,ast.SelectExpression):
   for v in x.variants:found['variant:'+v.key.name if isinstance(v.key,ast.Identifier) else 'number:'+v.key.value]+=1
  if isinstance(x,ast.BaseNode):
   for k,v in vars(x).items():
    if k!='span':walk(v)
  elif isinstance(x,list):
   for v in x:walk(v)
 walk(node)
 return found
all_en={};all_sv={};plain=[];lint_en={};lint_sv={}
group=sys.argv[1] if len(sys.argv)>1 else 'terminal'
for f in (root/'original').rglob('*.ftl'):
 if group=='terminal' and '/terminal/' not in str(f):continue
 if group!='terminal' and '/'+group+'/' not in str(f):continue
 rel=f.relative_to(root/'original')
 target=root/'reviewed'/str(rel).replace('/locales/en/','/locales/sv/')
 en,sv=entries(f),entries(target)
 assert en.keys()==sv.keys(),rel
 for k in en:
  target=sv[k]
  if k=='rover-vault-idle-after':
   # Swedish needs a singular branch even though English only has 60 and other.
   target=copy.deepcopy(target)
   select=target.value.elements[0].expression
   one=next(v for v in select.variants if isinstance(v.key,ast.Identifier) and v.key.name=='one')
   other=next(v for v in select.variants if isinstance(v.key,ast.Identifier) and v.key.name=='other')
   assert signature(one.value)==signature(other.value),(rel,k,'singular references')
   select.variants.remove(one)
  assert signature(en[k])==signature(target),(rel,k,signature(en[k]),signature(target))
  assert [a.id.name for a in en[k].attributes]==[a.id.name for a in sv[k].attributes],k
  def textparts(node):
   if isinstance(node,ast.TextElement):return [node.value]
   if isinstance(node,ast.BaseNode):return [t for key,v in vars(node).items() if key!='span' for t in textparts(v)]
   if isinstance(node,list):return [t for v in node for t in textparts(v)]
   return []
  plain.extend(textparts(sv[k].value))
  name=str(rel)+'::'+k
  all_en[name]=FluentSerializer().serialize_entry(en[k])
  all_sv[name]=FluentSerializer().serialize_entry(sv[k])
  def lint_text(entry):
   raw=FluentSerializer().serialize_entry(entry)
   return re.sub(r'(?m)^\s*\.[a-zA-Z0-9-]+ = ?', '', re.sub(r'^-?[a-zA-Z0-9-]+ = ?', '', raw)).strip()
  lint_en[name]=lint_text(en[k]);lint_sv[name]=lint_text(sv[k])
qa=root/'qa'/group;qa.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory() as td:
 t=pathlib.Path(td)
 (t/'en.json').write_text(json.dumps(lint_en,ensure_ascii=False))
 (t/'sv.json').write_text(json.dumps(lint_sv,ensure_ascii=False))
 (t/'sv.txt').write_text('\n'.join(plain))
 import polib
 po=polib.POFile()
 po.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for k in all_en:po.append(polib.POEntry(msgctxt=k,msgid=all_en[k],msgstr=all_sv[k]))
 po.save(str(t/'sv.po'))
 cmds={'lint':['l10n-lint',str(t/'sv.json'),'--reference',str(t/'en.json'),'--language','sv','--terminology','--glossary',str(root/'terminology.tsv'),'--format','json','--output',str(t/'lint.json')], 'msgfmt':['msgfmt','--check','-o','/dev/null',str(t/'sv.po')], 'consistency':['svlang','consistency',str(t/'sv.po')], 'svlang':['svlang','check','--file',str(t/'sv.txt')], 'hunspell':['hunspell','-d','sv_SE','-l']}
 status={}
 for name,cmd in cmds.items():
  r=subprocess.run(cmd,input=(t/'sv.txt').read_bytes() if name=='hunspell' else None,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  status[name]=r.returncode
  data=(t/'lint.json').read_bytes() if name=='lint' and (t/'lint.json').exists() else r.stdout
  (qa/(name+'.gz')).write_bytes(gzip.compress(data.replace(str(t).encode(),b'<temporary>'),mtime=0))
 (qa/'summary.json').write_text(json.dumps({'entries':len(all_en),'exit_codes':status,'note':'Fluent syntax, identifiers, variables, terms, attributes and selector variants verified. Spell and naturalness checks also flag Fluent syntax and names.'},indent=2)+'\n')
 print(len(all_en),status)
