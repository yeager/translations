from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-developer-faq-review-20261231/website-docs.sv.po'))
rules={831: [['stöds för donationslänkar', 'kan användas för donationslänkar']], 835: [['F-Droid stöder att lägga till den', 'I F-Droid kan du lägga till den']], 842: [['två versionsuppgifter, versionName', 'två versionsuppgifter, `versionName`'], ['och versionCode', 'och `versionCode`']], 843: [['och de ska byggas från samma kod', 'och byggena ska utgå från samma kod']], 844: [['från en godtycklig version av förrådets senaste incheckning', 'direkt från förrådets senaste incheckning utan att kontrollera om den är en utgåva']], 847: [['historiskt varit långsammare på att behandla', 'tidigare varit långsammare med att behandla']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(831,850)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
