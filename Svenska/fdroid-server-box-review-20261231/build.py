from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-server-overview-review-20261231/website-docs.sv.po'))
rules={
678:[('förbyggda Vagrant-avbildningar','färdigbyggda Vagrant-avbildningar')],
685:[('sker appbyggena isolerat','sker appbyggena i isolering')],
686:[('ett begränsat antal CPU-kärnor','ett begränsat antal processorkärnor')],
687:[('tvinga fram att ögonblicksbilden kastas och att allt byggs om från grunden','kassera ögonblicksbilden och bygga om allt från grunden')],
689:[('från en lokal SDK-installation, bland annat dessa','från en lokal SDK-installation, till exempel så här')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(675,693)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
