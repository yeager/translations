import gzip,json,collections,re,polib
from pathlib import Path
from fluent.syntax import FluentParser,ast
from fluent.syntax.visitor import Visitor
p=Path(__file__).parent
rows=json.load(gzip.open(p/'catalog.json.gz')); parser=FluentParser()
class Inspect(Visitor):
 def __init__(self):self.variables=set();self.text=[];self.refs=set()
 def visit_VariableReference(self,node):self.variables.add(node.id.name)
 def visit_TextElement(self,node):self.text.append(node.value)
 def visit_TermReference(self,node):self.refs.add('-'+node.id.name);self.generic_visit(node)
 def visit_MessageReference(self,node):self.refs.add(node.id.name);self.generic_visit(node)
def inspect(k,v):
 body=parser.parse(k+' '+(v or '')).body
 if len(body)!=1 or not isinstance(body[0],(ast.Message,ast.Term)):return None
 i=Inspect();i.visit(body[0]);return i
po=polib.POFile();po.metadata={'Project-Id-Version':'Luft Swedish review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
findings=[];texts=[];seen=set();counts=collections.Counter()
for r in rows:
 k=r['key'];ident='/'.join((r['area'],r['file'],k));assert ident not in seen,ident;seen.add(ident)
 a=inspect(k,r['source']);b=inspect(k,r['target'])
 counts['rows']+=1
 if not a or not b:
  findings.append({'key':ident,'issue':'parse','source':r['source'],'target':r['target']});continue
 if a.variables!=b.variables or a.refs!=b.refs:
  findings.append({'key':ident,'issue':'references','missing_variables':sorted(a.variables-b.variables),'extra_variables':sorted(b.variables-a.variables),'missing_refs':sorted(a.refs-b.refs),'extra_refs':sorted(b.refs-a.refs),'source':r['source'],'target':r['target']})
 if r['stale'] or r['state']!='translated':counts['noncurrent_or_untranslated']+=1
 source=' '.join(a.text).strip();target=' '.join(b.text).strip()
 if source and target:
  po.append(polib.POEntry(msgctxt=ident,msgid=source,msgstr=target));texts.append(target)
po.save(str(p/'catalog.po'))
(p/'text.txt').write_text('\n'.join(texts)+'\n')
(p/'structural.json').write_text(json.dumps(findings,ensure_ascii=False,indent=2)+'\n')
(p/'counts.json').write_text(json.dumps({**counts,'text_entries':len(po),'structural_candidates':len(findings)},indent=2)+'\n')
print(dict(counts),'text',len(po),'candidates',len(findings))
