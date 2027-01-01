import os,re,polib,json,collections
from pathlib import Path
from lxml import etree
p=Path(__file__).parent
po=polib.pofile(str(p/'baseline.po'))
source=etree.parse(os.path.expanduser('~/.cache/fdroidclient-l10n-source-20270102/app/src/main/res/values/strings.xml'))
keys={e.get('name') for e in source.getroot() if e.get('name') and e.get('translatable')!='false'}
contexts={e.msgctxt for e in po}
pat=r'%(?:\d+\$)?[a-zA-Z]'
rows=[]
focus=polib.POFile();focus.metadata=po.metadata
for e in po:
 if not e.msgid_plural:continue
 tokens=set(re.findall(pat,e.msgid+' '+e.msgid_plural))
 for form,s in e.msgstr_plural.items():
  expected=tokens
  # The source singular may use a literal 1 in place of %d.
  if form==0 and not re.findall(pat,e.msgid):expected=set()
  actual=set(re.findall(pat,s))
  rows.append(dict(context=e.msgctxt,form=form,source_tokens=sorted(expected),target_tokens=sorted(actual),match=actual==expected))
 focus.append(e)
focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(s for e in focus for s in e.msgstr_plural.values())+'\n')
report=dict(source_keys=len(keys),weblate_keys=len(contexts),missing=sorted(keys-contexts),extra=sorted(contexts-keys),forms=rows)
(p/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('Keys',len(keys),'plural forms',len(rows),'mismatches',sum(not r['match'] for r in rows))
