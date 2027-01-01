import os,re,polib,json,collections
from pathlib import Path
from lxml import etree
p=Path(__file__).parent
po=polib.pofile(str(p/'baseline.po'))
root=etree.parse(os.path.expanduser('~/.cache/fdroidclient-l10n-source-20270102/app/src/main/res/values/strings.xml')).getroot()
source={e.get('name'):e for e in root if e.get('name') and e.get('translatable')!='false'}
def normalize(s):
 return ' '.join(s.replace("\\'","'").replace('\\"','"').replace('\\n',' ').split())
pat=r'%(?:\d+\$)?[a-zA-Z]'
diff=[];formats=[];complex_keys=[]
for e in po:
 n=source.get(e.msgctxt)
 if n is None:continue
 if n.tag=='string' and not len(n):
  if normalize(n.text or '')!=normalize(e.msgid):diff.append(e.msgctxt)
 elif n.tag!='plurals':complex_keys.append(e.msgctxt)
 if not e.msgid_plural and collections.Counter(re.findall(pat,e.msgid))!=collections.Counter(re.findall(pat,e.msgstr)):
  formats.append(e.msgctxt)
report=dict(source_text_differences=diff,nonplural_format_differences=formats,complex_resources=complex_keys)
(p/'source-report.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
