from pathlib import Path
import collections,json,re,xml.etree.ElementTree as ET
import polib
r=Path(__file__).resolve().parent
def read(name):
    result={}
    for e in ET.parse(r/name).getroot():
        if e.tag=='string':result[(e.tag,e.get('name'))]=''.join(e.itertext())
        elif e.tag in ('plurals','string-array'):
            for i,x in enumerate(e):
                result[(e.tag,e.get('name'),x.get('quantity',str(i))) ]=''.join(x.itertext())
    return result
en,sv=read('values.xml'),read('values-sv.xml')
pattern=re.compile(r'%(?:\d+\$)?[-#+ 0,(]*\d*(?:\.\d+)?[a-zA-Z]')
issues=[]
for key in en.keys() & sv.keys():
    if collections.Counter(pattern.findall(en[key]))!=collections.Counter(pattern.findall(sv[key])):
        issues.append([key,'format mismatch'])
issues.extend([key,'missing'] for key in en.keys()-sv.keys())
p=polib.POFile()
p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv','Project-Id-Version':'Fossify Notes',
            'PO-Revision-Date':'2026-12-30 00:00+0000','Last-Translator':'Local audit','Language-Team':'Swedish'}
for key in sorted(en.keys() & sv.keys()):
    p.append(polib.POEntry(msgctxt='.'.join(key),msgid=en[key],msgstr=sv[key]))
p.save(str(r/'catalog.po'))
(r/'text.txt').write_text('\n'.join(sv.values()))
report={'english':len(en),'swedish':len(sv),'issues':issues}
(r/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
raise SystemExit(bool(issues))
