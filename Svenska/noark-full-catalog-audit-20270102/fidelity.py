import collections,html,json,re,xml.etree.ElementTree as ET
import polib
from pathlib import Path
p=Path(__file__).parent
po=polib.pofile(str(p/'live.po'))
tags=r'<(/?)([a-zA-Z][\w-]*)(?:\s[^<>]*?)?\s*(/?)>'
report={'entries':len(po),'untranslated':len(po.untranslated_entries()),'fuzzy':len(po.fuzzy_entries()),'tag_differences':[],'numeric_differences':[],'xml_examples':[]}
for e in po:
 a,b=collections.Counter(re.findall(tags,e.msgid)),collections.Counter(re.findall(tags,e.msgstr))
 if a!=b:report['tag_differences'].append(e.msgid[:100])
 nums=lambda s:collections.Counter(re.findall(r'(?<![\w])\d+(?:[.,]\d+)?',s))
 if nums(e.msgid)!=nums(e.msgstr):report['numeric_differences'].append({'source':e.msgid[:120],'target':e.msgstr[:120]})
 if e.msgid.startswith('&lt;?xml'):
  a,b=(ET.fromstring(html.unescape(s)) for s in (e.msgid,e.msgstr))
  nodes=lambda r:[(x.tag,sorted(x.attrib.items())) for x in r.iter()]
  report['xml_examples'].append({'source_elements':len(nodes(a)),'target_elements':len(nodes(b)),'same_structure_and_attributes':nodes(a)==nodes(b)})
(p/'fidelity.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print({k:len(v) if isinstance(v,list) else v for k,v in report.items()})
