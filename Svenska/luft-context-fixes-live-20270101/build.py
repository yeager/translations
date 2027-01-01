from pathlib import Path
import json,polib
from fluent.syntax import FluentParser,FluentSerializer,ast
root=Path(__file__).resolve().parent
snap=json.loads((root/'source.json').read_text())
proposals={
'live-pointer-older':'Servern erbjöd Luft { $offered }, som är äldre än den tidigare erbjudna versionen { $seen }, så inget hämtades',
'settings-printers-remove-confirm-description':'Utskriftsjobben som väntar på skrivaren avbryts.',
'settings-secure-boot-wrong-code':'Vid { $error } väljer du { $ok } och skriver koden igen.',
}
p=FluentParser();s=FluentSerializer()
def vars_in(x):
 if isinstance(x,ast.VariableReference):return {x.id.name}
 if isinstance(x,ast.BaseNode):return set().union(*(vars_in(v) for k,v in vars(x).items() if k!='span'))
 if isinstance(x,list):return set().union(*(vars_in(v) for v in x))
 return set()
po=polib.POFile();po.metadata={'Project-Id-Version':'Luft Swedish review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','Plural-Forms':'nplurals=2; plural=(n != 1);'}
out=[]
for x in snap:
 k=x['key'];v=proposals[k];en=p.parse_entry(k+' '+x['body']);sv=p.parse_entry(k+' = '+v)
 assert isinstance(en,ast.Message) and isinstance(sv,ast.Message) and vars_in(en)==vars_in(sv)
 out.append({'area':x['area'],'file':x['file'],'key':k,'source':x['body'],'previous':x['translation']['body'],'proposed':v})
 po.append(polib.POEntry(msgctxt=x['file']+':'+k,msgid=x['body'].removeprefix('= ').strip(),msgstr=v))
assert len(out)==len(proposals)
(root/'review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
(root/'text.txt').write_text('\n'.join(x['proposed'] for x in out)+'\n')
po.save(str(root/'review.po'))
