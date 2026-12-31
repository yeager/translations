from pathlib import Path
import polib,json
d=Path(__file__).parent
base=polib.pofile(str(d.parent/'fdroid-website-posts-sv-review/base.po'))
p=polib.pofile(str(d.parent/'fdroid-posts-review-4750-4889-20261231/website-posts.sv.po'))
assert len(base)==len(p)
for i,old,new in [(3504,"Båda dessa appar","Ingen av dessa båda appar"),(932,"nl.devluuk.sleepyWi-Fi","nl.devluuk.sleepywifi"),(3347,"Hur fungerar UnifiedPush i praktiken?","Hur fungerar UnifiedPush rent tekniskt?"),(2892,"de många dussinen bidragsgivare","tiotals bidragsgivare")]:
 assert old in p[i].msgstr,(i,old)
 p[i].msgstr=p[i].msgstr.replace(old,new)
 if i==3504: p[i].msgstr=p[i].msgstr.replace("behöver inte lagra","behöver lagra")
delta=polib.POFile();delta.metadata=p.metadata
changes=[]
for i,(a,b) in enumerate(zip(base,p,strict=True)):
 assert (a.msgid,a.msgctxt,a.msgid_plural)==(b.msgid,b.msgctxt,b.msgid_plural)
 if a.msgstr!=b.msgstr:
  changes.append(dict(index=i,source=b.msgid,before=a.msgstr,after=b.msgstr))
  delta.append(polib.POEntry(msgctxt=str(i),msgid=b.msgid,msgstr=b.msgstr))
p.save(str(d/'website-posts.sv.po'));delta.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
