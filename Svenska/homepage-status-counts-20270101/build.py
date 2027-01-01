import json,re,polib
from pathlib import Path
p=Path(__file__).parent
base=p.parent/'homepage-metrics-context-20270101/sv-common.json'
src=json.loads((p.parent/'homepage-evcc-followup-20270101/source-en.json').read_text())
sv=json.loads(base.read_text())
edits={
 'scrutiny.passed':('Godkända','Räknar godkända diskar.'),
 'scrutiny.failed':('Underkända','Räknar diskar som inte klarat kontrollen.'),
 'scrutiny.unknown':('Okända','Räknar diskar med okänd status.'),
 'openmediavault.passed':('Godkända','SMART-kontrollen räknar diskar.'),
 'openmediavault.failed':('Underkända','SMART-kontrollen räknar diskar.'),
 'fileflows.failed':('Misslyckade','Widgeten visar antalet misslyckade filer.'),
 'watchtower.containers_failed':('Misslyckade','Widgeten visar antalet misslyckade uppdateringar.'),
 'adguard.blocked':('Blockerade förfrågningar','Räknaren visar blockerade DNS-frågor.'),
 'adguard.filtered':('Filtrerade förfrågningar','Räknaren omfattar ersatta svar för säkert sökande och föräldrakontroll.'),
 'pihole.blocked_percent':('Andel blockerade','Värdet visas redan som procent.'),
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
