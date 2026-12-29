import json,polib
from pathlib import Path
b=Path('weblate-sv-batch-20261228');out=b/'verified-fixes-473';out.mkdir(exist_ok=True)
po=polib.pofile(str(b/'darktable-context-468.po'));n=0
for e in po:
 if e.msgid=='display name' and e.msgctxt=='preferences' and e.msgstr=='visa namn':
  e.msgstr='visningsnamn';n+=1
assert n==1,n
po.save(str(out/'darktable-sv.po'))
notes={'darktable':{'context':'preferences','source':'display name','before':'visa namn','after':'visningsnamn'},'yumaplayer':'De nio linterfelen i den syntetiska PO-filen gäller verkliga radbrytningar i källan och Androids korrekta bokstavliga \\n i XML. Ingen ändring av radbrytningarna i XML.', 'rotorflight':'Källan på raden I have read the above innehåller två öppningstaggar <strong>. Utkastet har korrekt stängning. Källan behöver rättas uppströms.'}
(out/'bedomning.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2))
print('darktable',n)
