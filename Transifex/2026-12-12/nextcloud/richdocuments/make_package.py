import json
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,ElementTree
D=Path(__file__).parent;rows=json.loads((D/'richdocuments-source.json').read_text())
tr={
'Collabora server version is out of date. Currently using %1$s, new version is available: %2$s':'Collabora-servern är föråldrad. Version %1$s används för närvarande. En ny version är tillgänglig: %2$s',
'Collabora Online text document generator':'Textdokumentgenerator för Collabora Online',
'Collabora Online spreadsheet generator':'Kalkylbladsgenerator för Collabora Online',
'{productName} is a powerful LibreOffice-based online office suite with collaborative editing, which supports all major documents, spreadsheet and presentation file formats and works together with all modern browsers.':'{productName} är en kraftfull webbaserad kontorssvit baserad på LibreOffice som låter flera personer redigera tillsammans. Den stöder de vanligaste filformaten för textdokument, kalkylblad och presentationer och fungerar i alla moderna webbläsare.',
'The settings only apply to compatible office files that are opened in Collabora Online':'Inställningarna gäller endast kompatibla kontorsfiler som öppnas i Collabora Online',
'The following options within Collabora Online will be disabled: Copy, Download, Export, Print':'Följande alternativ i Collabora Online inaktiveras: Kopiera, Ladda ned, Exportera, Skriv ut',
'Personal Settings for {productName}':'Personliga inställningar för {productName}',
'Templates inside of this directory will be added to the template selector of {productName}.':'Mallar i den här katalogen läggs till i mallväljaren för {productName}.',
}
assert len(rows)==len(tr)==8 and {x['source'] for x in rows}==set(tr)
targets=[{'id':x['id'],'key_id':x['key_id'],'source':x['source'],'target':tr[x['source']]} for x in rows]
(D/'richdocuments-targets.json').write_text(json.dumps(targets,ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Richdocuments\\n"','"Last-Translator: Jonatan Nyberg\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"PO-Revision-Date: 2026-12-12 00:00+0000\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for x in targets:po += [f'msgctxt {q("Transifex ID: "+x["id"])}',f'msgid {q(x["source"])}',f'msgstr {q(x["target"])}','']
(D/'richdocuments-reviewed-2026-12-12.sv.po').write_text('\n'.join(po))
tmx=Element('tmx',version='1.4');SubElement(tmx,'header',{'creationtool':'translation-review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'en','srclang':'en','datatype':'PlainText'});body=SubElement(tmx,'body')
for x in targets:
 tu=SubElement(body,'tu',{'tuid':x['id']});a=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'});SubElement(a,'seg').text=x['source'];b=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'});SubElement(b,'seg').text=x['target']
ElementTree(tmx).write(D/'richdocuments-reviewed-2026-12-12.tmx',encoding='utf-8',xml_declaration=True)
(D/'richdocuments-targets.txt').write_text('\n'.join(x['id'] for x in targets)+'\n');print('Prepared',len(targets),'targets')
