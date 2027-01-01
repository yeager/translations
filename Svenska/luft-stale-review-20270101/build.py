from pathlib import Path
import json
from fluent.syntax import FluentParser,FluentSerializer,ast
import polib
root=Path(__file__).resolve().parent
snap=json.loads(Path('/tmp/luft-babblebird-live.json').read_text())
proposals={
'luft-disks-luft-between-several':'{ $parts } ligger mellan Luft och det här utrymmet. Luft kan bara växa in i ledigt utrymme direkt intill.',
'luft-disks-luft-between-belongs':'{ $part } ligger mellan Luft och det här utrymmet och tillhör { $system }, som kanske inte längre kan starta om partitionen flyttas. Luft kan bara växa in i ledigt utrymme direkt intill.',
'luft-disks-luft-between-starts':'{ $part } ligger mellan Luft och det här utrymmet, och datorn behöver partitionen på dess nuvarande plats för att starta. Luft kan bara växa in i ledigt utrymme direkt intill.',
'luft-disks-luft-between-in-use':'{ $part } ligger mellan Luft och det här utrymmet och används av det körande systemet. Luft kan bara växa in i ledigt utrymme direkt intill.',
'luft-disks-luft-between-extended':'{ $part } ligger mellan Luft och det här utrymmet och finns inuti en utökad partition. Luft kan bara växa in i ledigt utrymme direkt intill.',
'luft-disks-luft-between-read-only':'{ $part } ligger mellan Luft och det här utrymmet, och { $drive } är skrivskyddad. Luft kan bara växa in i ledigt utrymme direkt intill.',
'disks-typed-name':'Skriv { $name } för att radera den här disken',
'disks-apply-final':'Det här går inte att ångra.',
'disks-apply-final-unmounts':'Partitioner som används avmonteras först. Det här går inte att ångra.',
}
p=FluentParser();ser=FluentSerializer()
def vars_in(x):
 if isinstance(x,ast.VariableReference):return {x.id.name}
 if isinstance(x,ast.BaseNode):return set().union(*(vars_in(v) for k,v in vars(x).items() if k!='span'))
 if isinstance(x,list):return set().union(*(vars_in(v) for v in x))
 return set()
po=polib.POFile();po.metadata={'Project-Id-Version':'Luft Swedish review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','Plural-Forms':'nplurals=2; plural=(n != 1);'}
out=[]
for area,rows in snap.items():
 for r in rows:
  if r['key'] not in proposals:continue
  k=r['key'];t=proposals[k];en=p.parse_entry(k+' '+r['body']);sv=p.parse_entry(k+' = '+t)
  assert isinstance(en,ast.Message) and isinstance(sv,ast.Message) and vars_in(en)==vars_in(sv),k
  out.append({'area':area,'file':r['file'],'key':k,'source':r['body'],'previous':r['translation']['body'],'proposed':t})
  po.append(polib.POEntry(msgctxt=r['file']+':'+k,msgid=r['body'].removeprefix('= ').strip(),msgstr=t))
assert len(out)==len(proposals)
(root/'review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
(root/'text.txt').write_text('\n'.join(x['proposed'] for x in out)+'\n')
po.save(str(root/'review.po'))
