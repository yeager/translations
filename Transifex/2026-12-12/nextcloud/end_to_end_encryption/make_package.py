import json
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,ElementTree
D=Path(__file__).parent;rows=json.loads((D/'e2e-source.json').read_text())
tr={
'A file or folder with this name already exists':'Det finns redan en fil eller mapp med det här namnet',
'"{char}" is not allowed in names':'Tecknet "{char}" får inte användas i namn',
'Name cannot end with "{extension}"':'Namnet får inte sluta med "{extension}"',
'Name is invalid':'Namnet är ogiltigt',
'Adds a "Debug encryption" action to encrypted folders, which shows their metadata. Requires end-to-end encryption in the browser.':'Lägger till åtgärden "Felsök kryptering" för krypterade mappar så att deras metadata visas. Kräver ände-till-ände-kryptering i webbläsaren.',
'Reset your end-to-end encryption keys and delete all encrypted folders.':'Återställ nycklarna för ände-till-ände-kryptering och ta bort alla krypterade mappar.',
'Could not save the end-to-end encryption in the browser setting':'Det gick inte att spara inställningen för ände-till-ände-kryptering i webbläsaren',
'End-to-end encryption in the browser':'Ände-till-ände-kryptering i webbläsaren',
'Warning: Only enable this option if you trust the server':'Varning: Aktivera bara det här alternativet om du litar på servern',
'All existing encrypted files and folders will be deleted.':'Alla befintliga krypterade filer och mappar tas bort.',
'Confirm and reset end-to-end encryption':'Bekräfta och återställ ände-till-ände-krypteringen',
'Could not rename "{name}"':'Det gick inte att byta namn på "{name}"',
}
assert len(rows)==len(tr)==12 and {x['source'] for x in rows}==set(tr)
targets=[{'id':x['id'],'key_id':x['key_id'],'source':x['source'],'target':tr[x['source']]} for x in rows]
(D/'e2e-targets.json').write_text(json.dumps(targets,ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud End-to-End Encryption\\n"','"Last-Translator: Jonatan Nyberg\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"PO-Revision-Date: 2026-12-12 00:00+0000\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for x in targets:po += [f'msgctxt {q("Transifex ID: "+x["id"])}',f'msgid {q(x["source"])}',f'msgstr {q(x["target"])}','']
(D/'e2e-reviewed-2026-12-12.sv.po').write_text('\n'.join(po))
tmx=Element('tmx',version='1.4');SubElement(tmx,'header',{'creationtool':'translation-review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'en','srclang':'en','datatype':'PlainText'});body=SubElement(tmx,'body')
for x in targets:
 tu=SubElement(body,'tu',{'tuid':x['id']});a=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'});SubElement(a,'seg').text=x['source'];b=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'});SubElement(b,'seg').text=x['target']
ElementTree(tmx).write(D/'e2e-reviewed-2026-12-12.tmx',encoding='utf-8',xml_declaration=True)
(D/'e2e-targets.txt').write_text('\n'.join(x['id'] for x in targets)+'\n');print('Prepared',len(targets),'targets')
