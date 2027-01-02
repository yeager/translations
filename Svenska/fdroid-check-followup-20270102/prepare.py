from pathlib import Path
import json,polib
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-live-fidelity-20270102/fdroidserver-sv.po'))
source="Using Java's jarsigner, not recommended for verifying APKs! Use apksigner"
after="Java-verktyget jarsigner används, vilket inte rekommenderas för verifiering av APK-filer! Använd apksigner"
e=next(e for e in po if e.msgid==source)
changes=[{'component':'fdroidserver','source':source,'context':e.msgctxt,'before':e.msgstr,'after':after}]
e.msgstr=after
po.save(str(p/'server-candidate.po'))
j=json.loads((p.parent/'fdroid-live-website-review-20270102/website.sv.json').read_text())
k='permdesc_getPackageSize'
v="Tillåter att appen hämtar storleken på sin kod, sina data och sin cache"
changes.append({'component':'website','key':k,'source':'Allows the app to retrieve its code, data, and cache sizes','before':j['permissions'][k],'after':v})
j['permissions'][k]=v
(p/'website-candidate.json').write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:f.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
