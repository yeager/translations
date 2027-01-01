import json,re,polib
from pathlib import Path
from fluent.syntax import FluentParser,ast
p=Path(__file__).parent
rows=json.loads((p.parent/'luft-problem-index-20270101/problems.json').read_text())
edits={
 'rover-search-truncated':('= { $count ->\n    [one] Visar den första träffen ({ $shown } av { $count }). Begränsa sökningen för att se färre.\n   *[other] Visar de första { $shown } av { $count } träffar. Begränsa sökningen för att se färre.\n}', 'Singularformen behöver avse en träff.'),
 'keyboards-entry-repeated':('= Samma tangentföljd som en annan post. Bara den sista posten används.', 'Tangentföljd förtydligar inmatningspostens nycklar.'),
}
po=polib.POFile()
po.metadata={'Project-Id-Version':'Luft Swedish review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
changes=[]; texts=[]
for r in rows:
 if r['key'] not in edits: continue
 after,reason=edits[r['key']]; src=r['source']
 for b in [src,after]:
  parsed=FluentParser().parse(r['key']+' '+b).body
  assert len(parsed)==1 and isinstance(parsed[0],ast.Message),r['key']
 assert set(re.findall(r'\$[\w-]+',src))==set(re.findall(r'\$[\w-]+',after))
 changes.append({**r,'after':after,'reason':reason})
 po.append(polib.POEntry(msgctxt=r['area']+'/'+r['key'],msgid=src[2:],msgstr=after[2:]))
 texts.append(after[2:])
assert len(changes)==len(edits)
po.save(str(p/'catalog.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(texts)+'\n')
