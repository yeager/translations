from pathlib import Path
import xml.etree.ElementTree as ET
import html, re, polib
p=Path(__file__).parent
raw=(p/'original.xliff').read_text()
key='com.artifex.mupdf.mini.app-summary'
pattern=r'(<trans-unit\b[^>]*\bid="'+re.escape(key)+r'"[^>]*>)(.*?)(</trans-unit>)'
m=re.search(pattern,raw,re.S)
assert m
source='Minimalist viewer for PDF, XPS, CBZ, unprotected EPUB, and FB2 documents'
target='Minimalistisk visare för PDF, XPS, CBZ, oskyddad EPUB och FB2'
assert len(target)<=80
unit=ET.fromstring(m.group())
assert unit.findtext('source')==source
body,n=re.subn(r'<target\b[^>]*>.*?</target>', '<target state="translated">'+html.escape(target,quote=False)+'</target>',m.group(2),flags=re.S)
assert n==1
start=m.group(1).replace('approved="no"','approved="no"')
out=raw[:m.start()]+start+body+m.group(3)+raw[m.end():]
before=ET.fromstring(raw);after=ET.fromstring(out)
def units(root):return {u.get('id'):ET.tostring(u) for u in root.iter('trans-unit')}
a,b=units(before),units(after)
assert a.keys()==b.keys() and [k for k in a if a[k]!=b[k]]==[key]
(p/'submitted.xliff').write_text(out)
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
po.append(polib.POEntry(msgctxt=key,msgid=source,msgstr=target))
po.save(str(p/'review.po'))
(p/'text.txt').write_text(target+'\n')
print('Verified',len(a),'units, one changed, target length',len(target))
