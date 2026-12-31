import polib,json
from pathlib import Path
p=polib.pofile('baseline.po')
changes={
 "Influential Cases":"Observationer med stort inflytande",
 "No influential cases found.":"Inga observationer med stort inflytande hittades.",
 "Potentially influential case, according to the selected influence measure.":"Observation med potentiellt stort inflytande enligt det valda inflytandemåttet.",
 "Influence measures could not be computed for some cases due to extreme values, try another measure.":"Inflytandemåtten kunde inte beräknas för vissa observationer på grund av extrema värden. Försök med ett annat mått.",
}
rows=[]
for e in p:
 if e.msgid in changes:
  rows.append(dict(source=e.msgid,before=e.msgstr,after=changes[e.msgid]));e.msgstr=changes[e.msgid]
 if e.msgid=='using the %1$d/%2$d row from a combined fit':
  new='använder %1$d av %2$d rader från en kombinerad modellanpassning'
  rows.append(dict(source=e.msgid,before=dict(e.msgstr_plural),after=new))
  e.msgstr_plural={0:new,1:new}
assert len(rows)==len(changes)+1
p.save('catalog.po')
Path('changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
