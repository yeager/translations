from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-nested-virtualization-review-20261231/website-docs.sv.po'))
rules={
709:[('om din CPU stöder stödet för _vmx_','om din CPU stöder _vmx_')],
711:[('nästling är aktiverad','nästlad virtualisering är aktiverad')],
716:[('krävs för nästling','krävs för nästlad virtualisering'),('ett cpu-block i domain-taggen','ett `cpu`-block i `domain`-taggen')],
729:[('samtala med','diskutera önskemålet med')]
}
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
(d/'reviewed.json').write_text(json.dumps(list(range(709,731)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
