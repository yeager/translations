import json
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,ElementTree
D=Path(__file__).parent;rows=json.loads((D/'lib-source.json').read_text())
tr={
'Your Nextcloud instance needs an update, but config.php is configured as read-only via "config_is_read_only".':'Din Nextcloud-instans behöver uppdateras, men config.php är skrivskyddad via inställningen "config_is_read_only".',
'Temporarily set "config_is_read_only" to false and make sure the config directory is writable for the web server, run the upgrade, then restore read-only mode.':'Ställ tillfälligt in "config_is_read_only" på false och se till att konfigurationskatalogen är skrivbar för webbservern. Kör sedan uppgraderingen och återställ därefter skrivskyddsläget.',
'Your Nextcloud instance needs an update, but the config directory is not writable.':'Din Nextcloud-instans behöver uppdateras, men konfigurationskatalogen är inte skrivbar.',
'Moving a share (%1$s) into another share (%2$s) is not allowed':'Det går inte att flytta en delning (%1$s) till en annan delning (%2$s)',
'Moving a share (%1$s) into another storage (%2$s) is not allowed':'Det går inte att flytta en delning (%1$s) till en annan lagringsplats (%2$s)',
'Moving a storage (%1$s) into a share (%2$s) is not allowed':'Det går inte att flytta en lagringsplats (%1$s) till en delning (%2$s)',
'Moving a storage (%1$s) into another storage (%2$s) is not allowed':'Det går inte att flytta en lagringsplats (%1$s) till en annan lagringsplats (%2$s)',
'View %s on X (formerly Twitter)':'Visa %s på X (tidigare Twitter)',
'PHP setting "%1$s" is not set to "%2$s".':'PHP-inställningen "%1$s" har inte värdet "%2$s".',
'Demonstrate a writing style that you would like to imitate':'Visa exempel på den skrivstil du vill efterlikna',
}
assert len(rows)==len(tr)==10 and {x['source'] for x in rows}==set(tr),(len(rows),set(x['source'] for x in rows)-set(tr))
targets=[{'id':x['id'],'key_id':x['key_id'],'source':x['source'],'target':tr[x['source']]} for x in rows]
(D/'lib-targets.json').write_text(json.dumps(targets,ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Server lib\\n"','"Last-Translator: Jonatan Nyberg\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"PO-Revision-Date: 2026-12-12 00:00+0000\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for x in targets:po += [f'msgctxt {q("Transifex ID: "+x["id"])}',f'msgid {q(x["source"])}',f'msgstr {q(x["target"])}','']
(D/'lib-reviewed-2026-12-12.sv.po').write_text('\n'.join(po))
tmx=Element('tmx',version='1.4');SubElement(tmx,'header',{'creationtool':'translation-review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'en','srclang':'en','datatype':'PlainText'});body=SubElement(tmx,'body')
for x in targets:
 tu=SubElement(body,'tu',{'tuid':x['id']});a=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'});SubElement(a,'seg').text=x['source'];b=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'});SubElement(b,'seg').text=x['target']
ElementTree(tmx).write(D/'lib-reviewed-2026-12-12.tmx',encoding='utf-8',xml_declaration=True)
(D/'lib-targets.txt').write_text('\n'.join(x['id'] for x in targets)+'\n')
print('Prepared',len(targets),'targets')
