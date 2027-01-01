import json,re,polib
from pathlib import Path
from fluent.syntax import FluentParser,ast
p=Path(__file__).parent
rows=json.loads((p.parent/'luft-problem-index-20270101/problems.json').read_text())
edits={
 'settings-security-encrypted-secure-boot':('= Krypterad med Secure Boot aktiverat','Använder ordlistans namn Secure Boot.'),
 'settings-security-secure-boot-off-description':('= Aktivera Secure Boot i datorns firmwareinställningar.','Secure Boot och firmware följer Lufts svenska stilguide och ordlista.'),
 'settings-extensions-from-folder':('= Från din egen mapp. Får köras i Luft, men tillägget har inte granskats.','Förtydligar att tillägget får köras men saknar granskning.'),
}
po=polib.POFile();po.metadata={'Project-Id-Version':'Luft Swedish review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
changes=[];texts=[]
for r in rows:
 if r['key'] not in edits:continue
 after,reason=edits[r['key']];src=r['source']
 for b in [src,after]:
  parsed=FluentParser().parse(r['key']+' '+b).body
  assert len(parsed)==1 and isinstance(parsed[0],ast.Message)
 assert set(re.findall(r'\$[\w-]+',src))==set(re.findall(r'\$[\w-]+',after))
 changes.append({**r,'after':after,'reason':reason})
 po.append(polib.POEntry(msgctxt=r['area']+'/'+r['key'],msgid=src[2:],msgstr=after[2:]));texts.append(after[2:])
assert len(changes)==len(edits)
po.save(str(p/'catalog.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(texts)+'\n')
