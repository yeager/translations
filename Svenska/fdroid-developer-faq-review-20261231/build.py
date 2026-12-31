from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-deployment-review-20261231/website-docs.sv.po'))
rules={814: [['Hur får jag med min app?', 'Hur får jag med min app i F-Droid?']], 819: [['appens ursprungsförråd enligt strukturen', 'appens ursprungsförråd, med katalogstrukturen']], 823: [['ett eget minimalt och auktoritativt metadataförråd', 'ett eget minimalt metadataförråd som är den auktoritativa källan']], 825: [['copyleft och tillåtande licenser', 'copyleftlicenser och tillåtande licenser']], 828: [['Apposter', 'Appposter']]}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(811,831)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
