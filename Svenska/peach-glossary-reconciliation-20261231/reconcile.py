import csv,collections,polib,json
from pathlib import Path
p=Path(__file__).resolve().parent
rows=list(csv.DictReader((p.parent/'peach-glossary-review-20261231/terms.csv').open()))
matches=collections.defaultdict(collections.Counter)
for file in ['/tmp/peach-live-settings.po','/tmp/peach-live-dev.po']:
 for e in polib.pofile(Path(file).read_text()):
  if e.msgid and e.msgstr:matches[e.msgid][e.msgstr]+=1
decisions={'云下载':'Molnhämtning','馆藏':'Samling','番号':'Utgåvekod','新手教程':'Guidad tur','横滑跳转步长':'Steg vid horisontellt svep','订阅源拉取':'Hämtning av prenumerationer'}
for r in rows:
 zh=r['source_zh'];r['ui_exact_matches']=json.dumps(matches[zh].most_common(4),ensure_ascii=False)
 if zh in decisions:r['proposed_sv']=decisions[zh]
with (p/'reconciled.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
print('Terms',len(rows),'contextual revisions',sum(r['source_zh'] in decisions for r in rows))
