import json,re,polib
from pathlib import Path
from fluent.syntax import FluentParser,ast
p=Path(__file__).parent
rows=json.loads((p/'inventory.json').read_text())
edits={
'inhibit-shortcuts-titled-app':'= Lufts egna kortkommandon fungerar inte så länge appen med fönstret ”{ $title }” har tagit över dem.',
'audio-device-title':'= Vilken ljudenhet kopplade du in?',
}
notes={
'inhibit-shortcuts-titled-app':'Förtydligar att appen tillfälligt tar över Lufts kortkommandon. Fönstertiteln bevaras.',
'crash-reports-contents':'Frågan syftar på rapportens innehåll.',
'audio-device-title':'Frågeformen återger frågan om vilken enhet som anslöts.',
'audio-device-headset':'Headset är etablerad svensk benämning.',
}
for r in rows:
 k=r['key']
 if k.startswith('keys-'):
  assert 'names printed on keyboards' in r['section']
  notes[k]='Tangentnamnet behålls enligt källans anvisning.'
 if k.startswith('print-paper-'):
  notes[k]='Pappersformatets etablerade namn behålls.'
assert set(notes)=={r['key'] for r in rows}
po=polib.POFile();po.metadata={'Project-Id-Version':'Luft prompts flagged review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
changes=[];texts=[]
for r in rows:
 k=r['key'];src=r['body'];before=r['translation']['body'];after=edits.get(k,before)
 assert set(re.findall(r'\{\s*([$-][\w-]+)',src))==set(re.findall(r'\{\s*([$-][\w-]+)',after)),k
 for b in [src,after]:
  parsed=FluentParser().parse(k+' '+b).body
  assert len(parsed)==1 and isinstance(parsed[0],ast.Message),k
 changes.append({'key':k,'file':r['file'],'source':src,'before':before,'after':after,'decision':'edited' if after!=before else 'retained','reason':notes[k]})
 po.append(polib.POEntry(msgctxt=k,msgid=src[2:],msgstr=after[2:]));texts.append(after[2:])
po.save(str(p/'catalog.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(texts)+'\n')
print('Reviewed',len(changes),'edited',len(edits))
