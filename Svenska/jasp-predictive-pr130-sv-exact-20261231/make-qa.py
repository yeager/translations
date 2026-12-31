import json,polib
from pathlib import Path
p=polib.POFile();p.metadata=polib.pofile('R-sv.po').metadata
for name in ['R','QML']:
 for e in polib.pofile(name+'-sv.po'):
  p.append(polib.POEntry(msgctxt=name+':'+(e.msgctxt or ''),msgid=e.msgid,msgstr=e.msgstr))
p.save('catalog.po')
r=polib.pofile('R-source.pot');live=json.loads(Path('R-live.json').read_text())
q=polib.pofile('QML-source.pot');old=polib.pofile('QML-baseline.pot')
rk={e.msgid for e in r};lk={e['source'][0] for e in live}
qk={(e.msgctxt,e.msgid) for e in q};oq={(e.msgctxt,e.msgid) for e in old}
report={'revision':'1c72757ae2d475dd37705d2d30ea76514b350069',
 'R':{'source':len(rk),'live_snapshot':len(lk),'reused':len(rk&lk),'new':len(rk-lk),'obsolete':len(lk-rk)},
 'QML':{'source':len(qk),'baseline_source':len(oq),'added':sorted(qk-oq),'removed':sorted(oq-qk),
        'live_swedish_baseline_verified':False}}
Path('source-diff.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
