import json,re,polib
from pathlib import Path
from fluent.syntax import FluentParser,ast
p=Path(__file__).parent
rows=json.loads((p/'inventory.json').read_text())
edits={
 'settings-keyboard-own-layout-description':'= Utgå från en layout och ändra vad som skrivs när du trycker på tangenterna',
 'settings-keyboard-repeat':'= Upprepa tangenttryckningar',
}
notes={
 'settings-display-resolution':'Bredd och höjd är Fluent-variabler med multiplikationstecken.',
 'settings-keyboard-own-layout-description':'Förtydligar att layouten styr vad tangenttryckningarna skriver.',
 'settings-keyboard-repeat':'Imperativet motsvarar inställningen Repeat keys.',
 'settings-keyboard-copilot-app':'App är korrekt svensk benämning.',
 'settings-shortcuts-category-system':'System är korrekt svensk kategoribeteckning.',
 'settings-shortcuts-category-media':'Media används konsekvent i katalogen för mediekortkommandon.',
 'settings-shortcuts-press-keys':'Uppmaningen är idiomatisk och motsvarar källan.',
}
for r in rows:
 if r['key'].startswith('settings-keys-'):
  assert 'as printed on keyboards' in r['section']
  notes[r['key']]='Tangentens märkning behålls enligt källkommentaren.'
assert set(notes)=={r['key'] for r in rows}
po=polib.POFile();po.metadata={'Project-Id-Version':'Luft Devices flagged review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
changes=[];texts=[]
for r in rows:
 k=r['key'];src=r['body'];before=r['translation']['body'];after=edits.get(k,before)
 assert set(re.findall(r'\{\s*([$-][\w-]+)',src))==set(re.findall(r'\{\s*([$-][\w-]+)',after))
 for b in [src,after]:
  parsed=FluentParser().parse(k+' '+b).body
  assert len(parsed)==1 and isinstance(parsed[0],ast.Message),k
 changes.append({'key':k,'file':r['file'],'source':src,'before':before,'after':after,'decision':'edited' if after!=before else 'retained','reason':notes[k]})
 po.append(polib.POEntry(msgctxt=k,msgid=src[2:],msgstr=after[2:]));texts.append(after[2:])
po.save(str(p/'catalog.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(texts)+'\n')
print('Reviewed',len(changes),'edited',len(edits))
