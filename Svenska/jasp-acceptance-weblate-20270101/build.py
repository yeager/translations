import json,polib,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(__file__).parent
live=polib.pofile(str(p/'QML-live.po'))
ts=ET.parse(p/'QML-source.ts')
source={(c.findtext('name')+'|',m.findtext('source')) for c in ts.findall('context') for m in c.findall('message')}
changes={
 ('BayesianSSMforAS|','Defect Count'):('Antal defekta enheter','Avser antalet defekta enheter bland de inspekterade, inte antalet enskilda fel.'),
 ('BayesianSSMforAS|','Posterior for latest defect rate'):('Posteriorfördelning för senaste felandelen','Anger att det är fördelningen för den senaste felandelen.'),
 ('BayesianSSMforAS|','Max tree depth'):('Maximalt träddjup','Anger den övre gränsen för träddjupet.'),
}
ledger=[];focus=polib.POFile();focus.metadata=live.metadata
for key,(after,reason) in changes.items():
 assert key in source,key
 matches=[e for e in live if (e.msgctxt,e.msgid)==key and not e.obsolete]
 assert len(matches)==1,key
 e=matches[0];assert e.translated() and not e.fuzzy
 ledger.append(dict(context=key[0],source=key[1],before=e.msgstr,after=after,reason=reason))
 e.msgstr=after
 focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=after))
live.save(str(p/'QML-merged.po'));focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(x['after'] for x in ledger)+'\n')
print('Reviewed',len(ledger),'of',len(live),'live entries')
