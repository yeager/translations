import json,polib
from pathlib import Path
units=json.loads(Path('live-units.json').read_text())
fixes={
219883586:"Varning! Enligt prediktionen överskrider processen tröskeln för sannolikheten att hamna utanför styrgränserna för första gången vid tidpunkten %1s.",
219883587:"Ingen varning. Enligt prediktionen överskrider processen inte tröskeln för sannolikheten att hamna utanför styrgränserna. Den högsta sannolikheten att hamna utanför styrgränserna är %.2f%%",
}
p=polib.POFile()
p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
changes=[]
for u in units:
 assert len(u['source'])==len(u['target'])==1
 t=fixes.get(u['id'],u['target'][0])
 p.append(polib.POEntry(msgid=u['source'][0],msgstr=t,msgctxt='Weblate unit '+str(u['id'])))
 if u['id'] in fixes: changes.append({'id':u['id'],'source':u['source'][0],'before':u['target'][0],'after':t})
assert len(changes)==len(fixes)
p.save('catalog.po')
Path('changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
Path('text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
