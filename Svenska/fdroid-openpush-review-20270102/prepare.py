from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'F-Droid fits into the whole Android': [
 ('den vedertagna ”rena datamängden”','den vedertagna ”rena datamängden”'),
 ('anger f-droid.org som källa till facit','använder f-droid.org som källa till referensdata')],
'In closing, it is important to highlight': [('Vi bygger verktyg som ska stödja människor.','Vi bygger verktyg som ska stödja människor utan att ersätta dem.')],
'Push messages are an essential part': [('en av de viktigaste pusselbitar som saknas','en av de viktigaste pusselbitarna som saknas'),('ett eget system för pushnotiser','ett eget system för pushmeddelanden')],
'Decentralized, self-hosted systems': [('måste falla tillbaka på mindre effektiv regelbunden förfrågan eller saknar helt stöd för aviseringar','måste falla tillbaka på mindre effektiva, regelbundna förfrågningar eller saknar helt stöd för aviseringar')],
'[OpenPush](https://bubu1.eu/openpush) is a self-hosted': [('en självhostad, fri alternativ implementation','en självhostad, fri alternativlösning')]
}
changes=[]
for prefix,subs in rules.items():
 matches=[e for e in po if e.msgid.startswith(prefix)]
 assert len(matches)==1
 e=matches[0];s=e.msgstr
 for a,b in subs:
  assert a in s,a
  s=s.replace(a,b)
 if s==e.msgstr:continue
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=s));e.msgstr=s
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:f.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
