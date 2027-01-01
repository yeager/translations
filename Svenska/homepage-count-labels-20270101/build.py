import json,re,polib
from pathlib import Path
p=Path(__file__).parent
base=p.parent/'homepage-status-counts-20270101/sv-common.json'
src=json.loads((p.parent/'homepage-evcc-followup-20270101/source-en.json').read_text())
sv=json.loads(base.read_text())
edits={
 'sonarr.wanted':('Saknade avsnitt','Widgeten hämtar wanted/missing.'),
 'radarr.wanted':('Filmer att hämta','Räknar tillgängliga bevakade filmer utan fil.'),
 'lidarr.wanted':('Saknade album','Widgeten hämtar wanted/missing.'),
 'readarr.wanted':('Saknade böcker','Widgeten hämtar wanted/missing.'),
 'miniflux.unread':('Olästa artiklar','Räknar olästa artiklar.'),
 'miniflux.read':('Lästa artiklar','Räknar lästa artiklar.'),
 'freshrss.unread':('Olästa artiklar','Räknar olästa artiklar.'),
 'booklore.reading':('Pågående läsning','Räknar böcker med lässtatus.'),
 'bookorbit.reading':('Pågående läsning','Räknar böcker med lässtatus.'),
 'netalertx.connected':('Anslutna enheter','Räknar anslutna enheter.'),
 'dockhand.stopped':('Stoppade','Räknar stoppade containrar.'),
 'dockhand.paused':('Pausade','Räknar pausade containrar.'),
}
changes=[];po=polib.POFile()
po.metadata={'Project-Id-Version':'Homepage Swedish review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
for path,(after,reason) in edits.items():
 a,b=path.split('.');before=sv[a][b];source=src[a][b]
 assert sorted(re.findall(r'{{.*?}}',source))==sorted(re.findall(r'{{.*?}}',after))
 sv[a][b]=after
 changes.append(dict(key=path,source=source,before=before,after=after,reason=reason))
 po.append(polib.POEntry(msgctxt=path,msgid=source,msgstr=after))
def flat(o,prefix=()):
 if isinstance(o,dict):
  for k,v in o.items():yield from flat(v,prefix+(k,))
 else:yield prefix,o
a,b=dict(flat(src)),dict(flat(sv))
assert a.keys()==b.keys()
for k in a:assert sorted(re.findall(r'{{.*?}}',a[k]))==sorted(re.findall(r'{{.*?}}',b[k])),k
(p/'sv-common.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'changed.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
po.save(str(p/'catalog.po'))
print('Verified',len(a),'keys and placeholders')
