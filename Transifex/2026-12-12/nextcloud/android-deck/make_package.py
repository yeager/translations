import json
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,ElementTree
D=Path(__file__).parent; rows=json.loads((D/'android-deck-source.json').read_text())
tr={
'Always load external resources':'Ladda alltid externa resurser',
'Automatically load external images in Markdown content':'Ladda automatiskt externa bilder i Markdown-innehåll',
'External images are hidden for your privacy':'Externa bilder döljs för att skydda din integritet',
'Show this time':'Visa den här gången',
'Show always':'Visa alltid',
'Could not open the board':'Det gick inte att öppna tavlan',
}
assert len(rows)==len(tr)==6 and {x['source'] for x in rows}==set(tr)
(D/'android-deck-targets.json').write_text(json.dumps([{'id':x['id'],'source':x['source'],'key':x['key'],'target':tr[x['source']]} for x in rows],ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Android Deck\\n"','"Last-Translator: Jonatan Nyberg\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"PO-Revision-Date: 2026-12-12 00:00+0000\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for x in rows:po += [f'msgctxt {q("Transifex ID: "+x["id"])}',f'msgid {q(x["key"])}',f'msgstr {q(tr[x["source"]])}','']
(D/'android-deck-reviewed-2026-12-12.sv.po').write_text('\n'.join(po))
root=Element('tmx',version='1.4');SubElement(root,'header',{'creationtool':'translation-review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'en','srclang':'en','datatype':'PlainText'});body=SubElement(root,'body')
for x in rows:
 tu=SubElement(body,'tu',{'tuid':x['id']});a=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'});SubElement(a,'seg').text=x['source'];b=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'});SubElement(b,'seg').text=tr[x['source']]
ElementTree(root).write(D/'android-deck-reviewed-2026-12-12.tmx',encoding='utf-8',xml_declaration=True)
(D/'android-deck-targets.txt').write_text('\n'.join(x['id'] for x in rows)+'\n')
