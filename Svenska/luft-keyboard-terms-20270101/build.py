import json,re,polib
from pathlib import Path
from fluent.syntax import FluentParser,ast
p=Path(__file__).parent
rows=json.loads((p/'inventory.json').read_text())
texts={
'keyboards-dead-full':'Det finns inte plats för fler dödtangenter',
'keyboards-layout-tab-dead':'Dödtangenter',
'keyboards-layout-export-compose':'Exportera dödtangenter som Compose-fil…',
'keyboards-inspector-edit-dead':'Redigera dödtangent',
'keyboards-symbol-dead-own':'Dödtangent: { $name }',
'keyboards-symbol-dead-standard':'Dödtangent, { $name }',
'keyboards-picker-own-dead':'Dina dödtangenter',
'keyboards-picker-standard-dead':'Vanliga dödtangenter',
'keyboards-dead-new':'Ny dödtangent',
'keyboards-dead-empty':'Inga dödtangenter ännu',
'keyboards-dead-remove':'Ta bort dödtangent',
'keyboards-dead-default-name':'Dödtangent { $number }',
'keyboards-pair-no-key':'Tryck på tangenten som ska följa dödtangenten',
'keyboards-pair-one-key':'Bara en tangent kan följa en dödtangent',
}
po=polib.POFile()
po.metadata={'Project-Id-Version':'Luft Swedish review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000'}
changes=[]
for r in rows:
 after='= '+texts[r['key']]
 for value in (r['source'],after):
  parsed=FluentParser().parse(r['key']+' '+value).body
  assert len(parsed)==1 and isinstance(parsed[0],ast.Message),r['key']
 assert set(re.findall(r'\$[\w-]+',r['source']))==set(re.findall(r'\$[\w-]+',after))
 changes.append({**r,'after':after})
 po.append(polib.POEntry(msgctxt=r['key'],msgid=r['source'][2:],msgstr=after[2:]))
po.save(str(p/'catalog.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(texts.values())+'\n')
